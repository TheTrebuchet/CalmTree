1. Species preset calibration (near-term, low cost)
  - [ ] Compute target crown-radius/height and crown-height-fraction curves for Birch, Sycamore, Oak from the
    Evans et al. SORTIE parameters (already in hand) — translate into branch_height ≈ 1 − CH/H and a
    crown-radius/DBH target per species.
  - [ ] Decide on DBH (trunk diameter) as the generator's "age/size" slider — it's the natural proxy and
    matches equation 6's asymptotic height curve.
  - [ ] Hand these three species' numeric tables to the coding session to fit branch_scaling/branch_maxangle
    against the real crown-radius ratio, rather than hand-tuning blind.
  - [ ] Get equivalent allometry for the other six species (elm, willow, magnolia, red alder, tulip tree,
    basic/plane) — Tallo database (Zenodo, CC-BY, no login wall) is the next source to try; coverage is
    height/diameter/crown-radius, no growth curves, so expect a thinner preset for those.
   
  2. Branch-level data (lower priority, higher cost)
  - [ ] Deprioritize chasing per-species branch-angle datasets — the one real measurement (Beyer et al.) found
    angle close to statistically uniform across species, suggesting it's not the differentiator worth chasing.
  - [ ] If branch-length/order data is ever wanted, the real source is TreeQSM .mat output (e.g. Wytham Woods
    dataset) — but that's a MATLAB/Python-TreeQSM parsing project on tens of GB of raw data, not a quick
    lookup. Only worth it if crown-envelope fitting (above) turns out insufficient.
    
  3. Engine upgrade: light/space-competition branching (bigger, separate effort)
  - [ ] Prototype a minimal Pałubicki-style vigor signal: grow in discrete steps, estimate each bud's
    light/crowding exposure against existing geometry, feed that into branch/dormancy decisions instead of (or
    alongside) fixed min/max angle rules.
  - [ ] Scope this as its own design pass once the current branch merge/bugfixes settle — it changes the
    generation model from top-down recursive to iterative/stateful, which is a real architectural shift, not a
    parameter tweak.
  - [ ] Possible smaller first step: just use it to drive self-shading/asymmetry (branches thin out on the
    shaded/crowded side) without full iterative regrowth — a cheaper partial version to test the idea before
    committing to the full simulation loop.
   
  4. Validation
  - [ ] Once species presets are in, spot-check generated trees' crown-radius/height ratios against the Evans
    curves at a few representative DBH values — this is the concrete "does our engine make sense" check the
    user asked for, and doesn't require any new data beyond what's already gathered.
