import math


def erlang_c(lam, mu, c):
    """Chance that a caller has to wait."""
    load = lam / mu
    if c <= load:
        return 1.0                      # not enough agents, everyone waits
    b = 1.0
    for k in range(1, c + 1):           # add one agent at a time
        b = load * b / (k + load * b)
    return b / (1 - (load / c) * (1 - b))


def avg_wait(lam, mu, c):
    """Average wait in seconds."""
    if c <= lam / mu:
        return math.inf                 # the queue grows forever
    return erlang_c(lam, mu, c) / (c * mu - lam) * 3600


def within(lam, mu, c, seconds):
    """Share of callers answered within a number of seconds."""
    if c <= lam / mu:
        return 0.0
    return 1 - erlang_c(lam, mu, c) * math.exp(-(c * mu - lam) * seconds / 3600)


def agents_needed(lam, mu, target=0.80, seconds=20):
    """Smallest number of agents that meets the target."""
    c = int(lam / mu) + 1
    while within(lam, mu, c, seconds) < target:
        c += 1
    return c


if __name__ == "__main__":
    # quick check against the notebook
    for c in [7, 8, 9]:
        print(c, round(erlang_c(120, 20, c), 3), round(avg_wait(120, 20, c), 1), round(within(120, 20, c, 20), 3))
    print("Sunday 10:00 needs", agents_needed(141.8, 17.9), "agents")