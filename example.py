def dispatch(jobs, priority):
    return min(jobs, key=priority, default=None)


def shortest(job):
    return job[0]


def earliest(job):
    return job[1]


if __name__ == "__main__":
    assert dispatch([(1,8),(2,3)],shortest) == (1,8)
    assert dispatch([(1,8),(2,3)],earliest) == (2,3)
    assert dispatch([],shortest) is None
    print("All examples passed")
