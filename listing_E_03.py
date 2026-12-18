# Listing E.3 (book code, exactly as printed)
from structcalc.materials import Timber, Steel
from structcalc.beam import Beam
 
p1 = Beam("Joist-1", Timber(), width=0.20, height=0.40, span=4.0,
          load=5000)
print(p1)
 
p2 = Beam("Beam-2", Steel(), width=0.05, height=0.10, span=6.0,
          load=12000)
print(p2)
