import cv2, glob, os

trace = cv2.imread("trace.png", 0)
fichiers = glob.glob("empreintes/*.png")
if trace is None or not fichiers:
    raise SystemExit("Il manque trace.png ou les images dans empreintes/")

t = cv2.resize(trace, None, fx=0.5, fy=0.5)
h, w = t.shape

def score(empreinte):
    e = cv2.resize(empreinte, None, fx=0.5, fy=0.5)
    best = (-1, 0, (0, 0))
    for angle in range(-60, 61, 3):
        M = cv2.getRotationMatrix2D((w/2, h/2), angle, 1)
        r = cv2.warpAffine(t, M, (w, h), borderMode=cv2.BORDER_REPLICATE)
        c = r[h//4:3*h//4, w//4:3*w//4]
        _, s, _, loc = cv2.minMaxLoc(cv2.matchTemplate(e, c, cv2.TM_CCOEFF_NORMED))
        if s > best[0]:
            best = (s, angle, loc)
    return best

res = sorted(((score(cv2.imread(f, 0)), f) for f in fichiers), reverse=True)

print("| Empreinte | Score | Angle |\n|---|---|---|")
for (s, a, _), f in res:
    print(f"| {os.path.basename(f)} | {s:.3f} | {a} |")

(s, a, (x, y)), f = res[0]
if s > 0.60:
    img = cv2.imread(f)
    ch, cw = 3*h//4 - h//4, 3*w//4 - w//4
    cv2.rectangle(img, (2*x, 2*y), (2*(x+cw), 2*(y+ch)), (0, 0, 255), 3)
    cv2.imwrite("coupable_annote.png", img)
    print("Coupable :", f)
else:
    print("INCONNU")
