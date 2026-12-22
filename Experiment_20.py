"""Burglary-alarm Bayesian network using explicit probability tables."""
P_B, P_E = .001, .002
def p_alarm(b, e): return {(True, True): .95, (True, False): .94, (False, True): .29, (False, False): .001}[(b, e)]
def p_call_a(a): return .90 if a else .05
def p_call_b(a): return .70 if a else .01

def joint(b, e, a, ca, cb):
    return (P_B if b else 1-P_B) * (P_E if e else 1-P_E) * (p_alarm(b,e) if a else 1-p_alarm(b,e)) * (p_call_a(a) if ca else 1-p_call_a(a)) * (p_call_b(a) if cb else 1-p_call_b(a))

if __name__ == "__main__":
    p = joint(True, False, True, True, True)
    numerator = sum(joint(b,e,a,True,True) for b in (False,True) for e in (False,True) for a in (False,True) if b)
    denominator = sum(joint(b,e,a,True,True) for b in (False,True) for e in (False,True) for a in (False,True))
    print(f"P(Burglary, no Earthquake, Alarm, both call) = {p:.8f}")
    print(f"P(Burglary | both call) = {numerator/denominator:.4f}")
