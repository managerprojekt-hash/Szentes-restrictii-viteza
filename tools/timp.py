"""Timpul pierdut într-o restricție de viteză (min/tren), pe categorii de tren.
t = L_ef·(1/v − 1/V)·60  +  (V − v)²/(2V)·(1/b + 1/a)/60
  L_ef = lungimea din B.A.R. (restricțiile punctuale: 50 m) + lungimea trenului
         (marfă 650 m, IC/IR 300 m, R/R-E 200 m): viteza restricției se ține până trece tot trenul;
  V    = viteza maximă a secției (marfă: cel mult 80 km/h); v = viteza restricției;
  b, a = decelerația de frânare și accelerația medie (m/s²), ipoteze ale autorului;
  al doilea termen (v, V în m/s) = pierderea la frânarea V→v plus pierderea la accelerarea v→V."""
CAT = {  # cod: (lungime tren km, a m/s², b m/s², viteză maximă proprie km/h)
    'IC': (0.30, 0.25, 0.50, None),   # IC/IR
    'R':  (0.20, 0.40, 0.60, None),   # R/R-E
    'M':  (0.65, 0.10, 0.30, 80),     # marfă
}
LP = 0.05   # lungimea restricției punctuale (≤ 50 m)


def tpierdut(ct, L, v, vx, cat='IC'):
    if ct not in ('L', 'P') or not v or not vx: return None
    lt, a, b, vmax = CAT[cat]
    V = min(vx, vmax) if vmax else vx
    if V <= v: return 0.0
    Lef = (L if (L and ct == 'L') else (L or LP)) + lt
    t1 = Lef * (1 / v - 1 / V) * 60
    Vs, vs = V / 3.6, v / 3.6
    t2 = (Vs - vs) ** 2 / (2 * Vs) * (1 / a + 1 / b) / 60
    return round(t1 + t2, 2)


def toate(ct, L, v, vx):
    return dict(pm=tpierdut(ct, L, v, vx, 'IC'), pmR=tpierdut(ct, L, v, vx, 'R'), pmM=tpierdut(ct, L, v, vx, 'M'))


if __name__ == '__main__':
    for args in [('L', 46.6, 10, 80), ('L', 1.0, 30, 120), ('P', 0.05, 30, 120), ('L', 1.0, 60, 80)]:
        print(args, toate(*args))
