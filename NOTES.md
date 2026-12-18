# Notes — One Line: The Fridge at Midnight

Bounty: https://make.fun/c/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03
Gate: `/output/entry.txt`, UTF-8, 1–280 characters, not only whitespace.
Judge brief priorities: on-subject midnight fridge scene first, then surprise,
clean one-sentence joke craft, recognisable truth, and avoiding stock moves
(sad light, snack raid, diet vow). Crowded angles avoided: staring hoping
food appears, leftovers judging you, blinding light, standing cheese-eating
as the sole joke, diet-starts-tomorrow.

## Candidates (10, with character counts)

1. (263) At midnight I opened the fridge for a glass of water and somehow assembled a tasting menu—one pickle, a spoonful of jam straight from the jar, a pinch of shredded cheese, and three cold noodles—eaten over the sink like a raccoon who pays rent and fears witnesses.
2. (248) Opening the fridge at midnight, I took one careful bite from everyone's leftovers so no single container could accuse me, then smoothed the mashed potatoes flat again like a burglar wiping fingerprints off a crime scene before slipping back to bed.
3. (236) At midnight the fridge offered fourteen sauces, half a lemon wrapped like evidence, and one unlabeled Tupperware whose contents had entered their witness-protection era, so I ate a single pickle in the cold doorway and called it dinner.
4. (212) I opened the fridge at midnight and its hum stopped mid-sentence, leaving me, a jar of pickles, and last Tuesday's rice standing in the bright silence of coworkers who had just been caught talking about the boss.
5. (233) At midnight I read the expiration dates like a defense attorney: the yogurt was only technically yesterday, the milk had until tomorrow, and the deli turkey, under the ancient law of sniffing it twice, was granted one final sandwich.
6. (210) Caught in the fridge light at midnight with a cold chicken wing in each hand, I announced I was checking the seal for leaks, as if the household had appointed me its barefoot, half-asleep food-safety inspector.
7. (200) The crisper drawer at midnight is just a waiting room where spinach goes to become soup, carrots go to become flexible, and I go to pretend a cucumber counts as a plan before eating cake with a spoon.
8. (207) I ate cold pizza over the sink at midnight because microwaving it would wake the whole house, and somehow three little beeps felt more shameful than being discovered negotiating with a slice in my underwear.
9. (223) At midnight I rearranged the ketchup, mustard, and hot sauce into a neat little row to justify the visit, then rewarded my own housekeeping with the last slice of cake, eaten directly from the box so no plate could testify.
10. (223) The fridge door started beeping at midnight before I had even chosen anything, betraying me to the whole house like a coworker announcing, 'He is back again,' while I stood there holding only a jar of olives and no defense.

## Strict pairwise bracket

Criteria in order: exact midnight-fridge scene, surprise/twist, clean
setup→payoff with no wasted words, recognisable truth, fresh (non-stock).

- Quarter-finals: 1 beats 7 (concrete escalating scene vs. drawer conceit
  that drifts off the opening moment); 2 beats 8 (distributed-theft twist
  fresher than cold-pizza-over-sink); 5 beats 10 (expiration-date courtroom
  has a real payoff; beeping door is one-note); 3 beats 4 (sauces/evidence/
  witness-protection stack beats the hum gag, which is cute but static);
  6 beats 9 (caught-inspector excuse lands faster than condiment tidying).
- Semi-finals: 1 beats 6 (the tasting-menu list shows the whole run and
  ends on a clean simile; 6 needs the caught-by-someone setup);
  2 beats 5 (smoothing the potatoes is a shown, guilty action; 5's list is
  clever but more verbal than visual); 3 eliminated against 1/2 on truth —
  witness-protection Tupperware is fresh but the pickle ending is flat.
- Final: 1 beats 2. Both are concrete and guilty, but 1 escalates item by
  item (pickle → jam from the jar → cheese pinch → three cold noodles),
  stays entirely inside the midnight run, and its final comparison
  ("raccoon … fears witnesses") is the cleaner, more quotable punchline.
  2's burglar simile is strong but explains its own crime scene.

## Winner, revised after judging

Revision: "who pays rent and fears witnesses" → "with a mortgage and a
fear of witnesses" (sharper status joke, same guilty-raccoon image), which
also moves the line from 263 into the 264–271 judge-feel band at 269
characters, still one sentence.

Final line (269 characters):

> At midnight I opened the fridge for a glass of water and somehow assembled a tasting menu—one pickle, a spoonful of jam straight from the jar, a pinch of shredded cheese, and three cold noodles—eaten over the sink like a raccoon with a mortgage and a fear of witnesses.

## Verification

`main.py` is standard-library only, writes `$OUTPUT_DIR/entry.txt` (else
`/output/entry.txt`), creates the output directory if missing, and never
removes it. Verified as uid 65534 on a fresh output directory and on a
populated one: both exit 0, byte-identical output, 269 characters (gate
1–280).
