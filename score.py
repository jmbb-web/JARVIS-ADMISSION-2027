"""Provisional component calculations only; no personal data is saved."""
def masan(grades):
    if len(grades)!=2 or any(not 1<=g<=9 for g in grades): raise ValueError("Two grades 1–9 required")
    return sum(200-13*(g-1) for g in grades)
def gimcheon(korean,math,english_converted,inquiry,history_bonus):
    return round(9*(.4*max(korean,math)+.4*english_converted+.2*inquiry)+history_bonus,2)
if __name__=="__main__":
    import argparse
    p=argparse.ArgumentParser(description="Provisional scores, not official totals")
    p.add_argument("--masan",nargs=2,type=int)
    p.add_argument("--gimcheon",nargs=5,type=float)
    a=p.parse_args()
    if a.masan: print(masan(a.masan))
    if a.gimcheon: print(gimcheon(*a.gimcheon))
