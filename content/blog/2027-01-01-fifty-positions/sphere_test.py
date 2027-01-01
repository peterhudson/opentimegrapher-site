#!/usr/bin/env python3
"""Measure a watch's rate in evenly spread positions on a motorised stand, then draw the sphere.

  python3 sphere_test.py run my-watch --lift 52 --bph 28800      measure
  python3 sphere_test.py map my-watch                            draw my-watch/sphere.html

Needs Python 3.9 or newer, NumPy, and Open Timegrapher 1.3 with its stand set up (Settings > Stations).
The map also needs sphere.html, from the same page as this script, in the same folder as the script.

Before the first run: fit the watch, then run with --tour. It visits every position without listening.
Watch it all the way round, ready to switch the stand's power off, and check that the watch, strap and
cables clear the frame everywhere. Run it again after any remount.

run stops at the first move that fails, or if the stand is more than 2 degrees off before or after listening.
Then, and on Ctrl+C, it switches the servos' torque off where they stand. The same command carries on from where it stopped.
Every stop is a row in my-watch/readings.csv, and its sound is kept in my-watch/takes.
Licence: public domain (CC0). Change it as you like."""
import argparse, csv, json, math, re, signal, subprocess, sys, time
from pathlib import Path
import numpy as np

# The side of the watch facing the ceiling: x towards 3 o'clock, y towards 12, z out of the dial.
SIX = {"dial up": (0, 0, 1), "dial down": (0, 0, -1), "6 down": (0, 1, 0),
       "12 down": (0, -1, 0), "9 down": (1, 0, 0), "3 down": (-1, 0, 0)}
FIELDS = ["stop", "position", "x", "y", "z", "unix_time", "rate_s_per_day", "amplitude_deg", "beats"]


def spread(n):
    """n points that push each other apart over the sphere, with the six standard positions held still."""
    fixed, best = np.array(list(SIX.values()), float), None
    for attempt in range(8):
        X = np.random.default_rng(attempt).normal(size=(n, 3))
        X /= np.linalg.norm(X, axis=1)[:, None]
        X[:6] = fixed
        for k in range(6000 if n > 6 else 0):
            d = X[:, None] - X[None]
            q = (d ** 2).sum(-1) + np.eye(n)
            push = (d / q[..., None] ** (3 if k < 3000 else 6)).sum(1)
            push -= (push * X).sum(1)[:, None] * X
            push[:6] = 0
            X = X + push / np.linalg.norm(push, axis=1).max() * .05 * (1 - k / 6000)
            X /= np.linalg.norm(X, axis=1)[:, None]
        gap = np.degrees(np.arccos(np.clip((X @ X.T - 2 * np.eye(n)).max(1), -1, 1))).min()
        if best is None or gap > best[0]:
            best = gap, X
    return best[1]


def angles(u, limits):
    """The stand's rotation and tilt that bring side u of the watch to the top."""
    x, y, z = map(float, u)
    if y > .99999:
        return 0., 0.
    r0 = math.degrees(math.acos(max(-1, y)))
    for r in (-r0, r0):
        s = math.sin(math.radians(r))
        t = 0. if y < -.99999 else math.degrees(math.atan2(z / s, -x / s))
        if abs(t - 90) < .1:                                    # flat: use the other way round, tilt at -90
            continue
        if limits["rotation"][0] < r < limits["rotation"][1] and limits["tilt"][0] < t < limits["tilt"][1]:
            return round(r, 1), round(t, 1)
    sys.exit(f"The stand can't reach {u} inside its limits {limits}. Nothing has moved.")


def app(a, *args):
    r = subprocess.run([a.timegrapher, *args], capture_output=True, text=True)
    if r.returncode:
        raise RuntimeError(r.stderr.strip() or f"timegrapher {args[0]} failed")
    return json.loads(r.stdout)


def run(a):
    if a.tiles < 6 or a.passes < 1:
        sys.exit("Use at least 6 positions and 1 pass.")
    here, ctl = Path(a.folder), ["--controller", a.controller] if a.controller else []
    servos = lambda: {s["role"]: s for s in app(a, "stand", "--json", "read", *ctl)["servos"] if s.get("role")}
    now = servos()
    if len(now) < 2 or any(s.get("angle_deg") is None for s in now.values()):
        sys.exit("The stand isn't set up, or a servo doesn't answer. Nothing has moved. See Settings > Stations in the app.")
    limits = {k: s["limits_deg"] for k, s in now.items()}

    def check(name, **asked):
        at = {k: s.get("angle_deg") for k, s in servos().items()}
        if any(at.get(k) is None or abs(at[k] - deg) > 2 for k, deg in asked.items()):
            raise RuntimeError(f"at {name}, asked for {asked} and the stand reads {at}")

    plan_file, out = here / "plan.json", here / "readings.csv"
    settings = dict(tiles=a.tiles, passes=a.passes, settle=a.settle, listen=a.listen, lift=a.lift, bph=a.bph)
    if plan_file.exists() and not a.tour:
        plan = json.loads(plan_file.read_text())
        if plan["settings"] != settings:
            sys.exit(f"{plan_file} was made with {plan['settings']}. Use the same settings or a new folder.")
    else:
        X, names = spread(a.tiles), list(SIX) + [f"tile {i}" for i in range(7, a.tiles + 1)]
        rng, order, home = np.random.default_rng(1), [], 2      # 6 Down first, after every 4 stops, and last
        for _ in range(a.passes):
            for k, i in enumerate(rng.permutation([i for i in range(a.tiles) if i != home])):
                order += [home, int(i)] if k % 4 == 0 else [int(i)]
        plan = dict(settings=settings, order=order + [home],
                    positions=[dict(name=n, u=[round(float(v), 5) for v in u]) for n, u in zip(names, X)])
    P, order = plan["positions"], plan["order"]
    move_to = [angles(p["u"], limits) for p in P]               # refuses before anything moves
    start = 0
    if a.tour:
        order = list(range(len(P))) + [2]
    elif out.exists():
        start = sum(1 for _ in open(out)) - 1
    else:
        here.mkdir(parents=True, exist_ok=True)
        plan_file.write_text(json.dumps(plan, indent=1))
        out.write_text(",".join(FIELDS) + "\n")
    print(f"{len(order) - start} stops, about {(len(order) - start) * ((0 if a.tour else a.settle + a.listen) + 9) / 3600:.1f} hours")
    print("The app reads the stand at " + ", ".join(f"{k} {s['angle_deg']:.0f}" for k, s in now.items()) + " degrees (6 down is 0 and 0).")
    if input("Does the real stand match, and is everything clear of it? Type yes to start: ").strip().lower() != "yes":
        sys.exit("Nothing has moved.")
    for name in ("SIGTERM", "SIGHUP"):                          # closing the terminal stops it as Ctrl+C does
        if hasattr(signal, name):
            signal.signal(getattr(signal, name), signal.default_int_handler)
    try:
        visit(a, here, out, ctl, P, move_to, order, start, check)
    except (RuntimeError, OSError, ValueError, KeyboardInterrupt) as e:
        let_go(a, str(e))
    print("Done.")


def visit(a, here, out, ctl, P, move_to, order, start, check):
    for i in range(start, len(order)):
        p, (rot, tilt) = P[order[i]], move_to[order[i]]
        app(a, "stand", "--json", "move", *ctl, f"--rotation={rot}", f"--tilt={tilt}")
        check(p["name"], rotation=rot, tilt=tilt)
        if a.tour:
            print(f"{i + 1}/{len(order)} {p['name']}", flush=True)
            continue
        time.sleep(a.settle)
        heard = time.time() + a.listen / 2
        lift = ["--lift", str(a.lift), "--bph", str(a.bph)]
        # The app's labels cover the usual positions only, so every take is filed as DU. readings.csv has the real one.
        take = app(a, "record", str(here / "takes" / f"{i + 1:03d}"), "--json", "--position", "DU", "--seconds", str(a.listen),
                   *lift, *(["--device", a.device] if a.device else []))["take"]
        check(p["name"], rotation=rot, tilt=tilt)              # with the torque off it can sag while it listens
        m = app(a, "analyze", "--json", *lift, str(next(Path(take).glob("audio-*"))))   # the whole recording
        share = m["beats_found_fraction"]
        if share is None or share < .9 or m["rate_s_per_day"] is None or m["amplitude_deg"] is None:
            sys.exit(f"Stopped at {p['name']}: the watch wasn't heard clearly. Check the microphone, then run this again.")
        with open(out, "a", newline="") as f:
            csv.writer(f).writerow([i + 1, p["name"], *p["u"], round(heard), round(m["rate_s_per_day"], 2),
                                    round(m["amplitude_deg"], 1), m["beats_found"]])
        print(f"{i + 1}/{len(order)} {p['name']}: {m['rate_s_per_day']:+.1f} s/d, {m['amplitude_deg']:.0f} degrees", flush=True)


def let_go(a, why):
    """Switch the servos' torque off: a servo already sent somewhere goes on turning after this script stops."""
    try:
        app(a, "stand", "--json", "release", *(["--controller", a.controller] if a.controller else []))
    except (RuntimeError, OSError, ValueError, KeyboardInterrupt) as e:
        sys.exit(f"\nStopped{': ' + why if why else ''}. The servos may still be on ({e}). Switch the stand's power off.")
    sys.exit(f"\nStopped{': ' + why if why else ''}. The servos' torque is off. Check the stand, then run the same command to carry on.")


def fit(rows):
    """One rate per position, after taking off a straight drift and, away from flat, the rate that goes with amplitude."""
    names = list(dict.fromkeys(r["position"] for r in rows))
    U = np.array([next([float(r[k]) for k in "xyz"] for r in rows if r["position"] == n) for n in names])
    y, amp, t = (np.array([float(r[k]) for r in rows]) for k in ("rate_s_per_day", "amplitude_deg", "unix_time"))
    at = np.array([names.index(r["position"]) for r in rows])
    here = np.eye(len(names))[at]
    own = np.array([amp[at == i].mean() for i in range(len(names))])
    X = np.c_[here, (t - t.mean()) / 3600, (amp - own[at]) * (abs(U[at, 2]) < math.sin(math.radians(67.5)))]
    spare = len(y) - np.linalg.matrix_rank(X)
    if spare < 5:                                               # too few repeats to correct or to judge the scatter
        print("Not enough repeats to correct for drift and amplitude or to give a ± figure. Use --passes 2 or more.")
        return names, U, here.T @ y / here.sum(0), None
    c = np.linalg.lstsq(X, y, rcond=None)[0]
    K = np.linalg.pinv(X.T @ X) * ((y - X @ c) ** 2).sum() / spare
    n, se = len(names), np.sqrt(np.diag(K))
    print(f"Drift {c[n]:+.2f} ± {se[n]:.2f} s/d per hour. Rate against amplitude {c[n + 1]:+.2f} ± {se[n + 1]:.2f} s/d per degree.")
    print(f"Each position's rate is good to about ±{se[:n].mean():.1f} s/d.")
    return names, U, c[:n], K[:n, :n]


def label(u):
    lean = round(math.degrees(math.asin(max(-1, min(1, u[2])))))
    if abs(lean) > 89:
        return "Dial up" if lean > 0 else "Dial down"
    h = round((math.degrees(math.atan2(u[0], u[1])) + 180) % 360 / 15) / 2 % 12
    return f"{int(h) or 12}{':30' if h % 1 else ''} Down" + (f", dial leaning {abs(lean)}° {'up' if lean > 0 else 'down'}" if abs(lean) > 1 else "")


def draw(a):
    here = Path(a.folder)
    rows = list(csv.DictReader(open(here / "readings.csv")))
    names, U, v, K = fit(rows)
    dirs = np.random.default_rng(1).normal(size=(200000, 3))
    dirs /= np.linalg.norm(dirs, axis=1)[:, None]
    area = np.bincount((dirs @ U.T).argmax(1), minlength=len(U)) / len(dirs)    # each position's share of the sphere
    six = [names.index(n) for n in SIX if n in names]
    mean = float(area @ v)
    size = 2.2 / math.sqrt(len(U))                              # width of the smooth fill between dots
    near = lambda A, B: np.exp(-((A[:, None] - B[None]) ** 2).sum(-1) / (2 * size ** 2))
    w = np.linalg.solve(near(U, U) + 1e-6 * np.eye(len(U)), v - mean)
    def points(ix):
        out = []
        for i in ix:
            x, y, z = (round(float(c), 5) for c in U[i])
            top = round(math.degrees(math.atan2(x, y)) % 360, 1)
            out.append(dict(el=round(math.degrees(math.asin(z))), top=0 if abs(z) > .9999 else 180 if abs(top - 180) < .1 else top,
                            v=round(float(v[i]), 2), n=label(U[i]), x=x, y=y, z=z, w=round(float(w[i]), 4)))
        return out
    sets = [dict(label=f"{len(U)} positions", m=mean, s=size, avg=mean, pts=points(range(len(U))))]
    if len(six) == 6:
        sets.insert(0, dict(label="6 positions", only=1, m=mean, s=size, avg=float(v[six].mean()), pts=points(six)))
        gap = area.copy()
        gap[six] -= 1 / 6
        print(f"Average: {v[six].mean():+.1f} s/d over the six standard positions, {mean:+.1f} over the whole sphere"
              + (f" (difference {-gap @ v:+.1f} ± {math.sqrt(gap @ K @ gap):.1f})." if K is not None else "."))
    for word, i in (("Fastest", v.argmax()), ("Slowest", v.argmin())):
        print(f"{word}: {v[i]:+.1f} s/d, {label(U[i])}")
    data = json.dumps(dict(mean=mean, span=max(1, math.ceil(abs(v - mean).max())), start=len(sets) - 1, sets=sets))
    page = (Path(__file__).parent / "sphere.html").read_text(encoding="utf-8")
    page, n = re.subn(r"const A=\{.*?\};let D", lambda _: f"const A={data};let D", page, count=1, flags=re.S)
    if not n:
        sys.exit("sphere.html isn't the file this script expects.")
    page = re.sub(r"<title>.*?</title>", "<title>Watch rate sphere</title>", page, count=1)
    (here / "sphere.html").write_text(page, encoding="utf-8")
    print(f"Open {here / 'sphere.html'} in a browser (it loads its 3D library from the internet).")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("run", help="move the stand, listen, and write readings.csv")
    r.add_argument("folder")
    r.add_argument("--lift", type=float, required=True, help="the movement's lift angle, degrees")
    r.add_argument("--bph", type=int, required=True, help="beats per hour")
    r.add_argument("--tiles", type=int, default=50, help="positions, the six standard ones included (default 50)")
    r.add_argument("--passes", type=int, default=2, help="times round all of them (default 2)")
    r.add_argument("--settle", type=float, default=15, help="seconds to wait after each move (default 15)")
    r.add_argument("--listen", type=float, default=60, help="seconds to record at each stop (default 60)")
    r.add_argument("--device", help="sound input, as `timegrapher devices` names it")
    r.add_argument("--controller", help="stand controller, as `timegrapher stand list` shows it")
    r.add_argument("--timegrapher", default="timegrapher", help="path to the command-line program")
    r.add_argument("--tour", action="store_true", help="visit every position once without listening")
    sub.add_parser("map", help="draw the sphere from readings.csv").add_argument("folder")
    a = ap.parse_args()
    try:
        run(a) if a.cmd == "run" else draw(a)
    except (RuntimeError, OSError) as e:
        sys.exit(f"Stopped: {e}")
    except (KeyboardInterrupt, EOFError):
        sys.exit("\nStopped. Nothing is moving.")
