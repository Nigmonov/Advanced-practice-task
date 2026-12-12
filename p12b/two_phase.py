"""2PC simulyatsiyasi (xotirada, nosozlikdan tiklashsiz)."""
class Participant:
    def __init__(self, can_commit=True):
        self.can_commit, self.state = can_commit, "boshlangich"

    def prepare(self):
        self.state = "tayyor" if self.can_commit else "rad"
        return self.can_commit

    def commit(self):
        self.state = "saqlandi"

    def abort(self):
        self.state = "bekor"

def two_phase_commit(participants):
    ok = all(p.prepare() for p in participants)
    for p in participants:
        p.commit() if ok else p.abort()
    return ok
