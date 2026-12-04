class MESI:
    """Single-line atomic snooping reference model."""
    def __init__(self, cores):
        if cores<1: raise ValueError("cores")
        self.states=["I"]*cores
    def access(self, core, write=False):
        if not 0<=core<len(self.states): raise IndexError(core)
        if write:
            self.states=["I"]*len(self.states); self.states[core]="M"
        elif self.states[core]=="I":
            peers=[i for i,s in enumerate(self.states) if s!="I"]
            for i in peers: self.states[i]="S"
            self.states[core]="S" if peers else "E"
        return tuple(self.states)
