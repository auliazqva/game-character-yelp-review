#!/usr/bin/env python3
"""Your Game Character's One-Line Yelp Review of How You Play.

Workshop: 16 candidates, each scored on the judge's published criteria --
character voice/pettiness, one concrete recognisable habit, twist landing,
star-rating doing joke work, word economy, originality -- with a penalty
for stock tropes (walks into walls / hoards potions / never heals / plain
AFK) unless freshly twisted. Winner writes /output/entry.txt (<=199 chars).
"""

# (line, voice, habit, twist, rating, economy, originality, stock_penalty)
CANDIDATES = [
    # Dodge-roll spam, escalating to a wedding: habit every Souls player
    # recognises, knightly pettiness, last clause re-reads the whole line.
    ("★★☆☆☆ I'm a knight, yet he makes me dodge-roll through doorways, "
     "down stairs, and into my own wedding. We have legs. I checked "
     "during the vows.", 10, 10, 10, 8, 9, 10, 0),
    ("★★☆☆☆ He makes me dodge-roll through doorways, down stairs, and "
     "into my own wedding. We have legs. I checked during the vows.",
     8, 10, 10, 8, 10, 10, 0),
    # Save-scumming dialogue choices.
    ("★★☆☆☆ He reloads my whole life if a shopkeeper frowns, then calls "
     "me the Chosen One. Sir, you have chosen me 14 times before "
     "breakfast.", 9, 9, 9, 8, 9, 8, 0),
    # Stat-gear clown suit.
    ("★☆☆☆☆ Saved the kingdom in a bucket helmet, wedding dress, and one "
     "clown shoe because '+2 defense.' I have a legend to uphold and no "
     "dignity left.", 9, 9, 8, 8, 8, 9, 0),
    # Looting every drawer while the quest burns.
    ("★★☆☆☆ The village burns, my mother is missing, and he's opening "
     "every drawer for 3 gold and a spoon. Heroism, but make it "
     "burglary.", 9, 10, 9, 8, 9, 8, 0),
    # AFK, but with a specific wall, rain, sandwich and screensaver twist.
    ("★☆☆☆☆ Left me facing a wall in the rain for 3 hours while he made "
     "a sandwich. I am a knight, not a screensaver with trauma.",
     9, 9, 8, 8, 9, 7, 2),
    # Mid-fight cheese-wheel force-feeding instead of potions.
    ("★☆☆☆☆ Mid-dragon fight he pauses time to force-feed me 47 cheese "
     "wheels, then acts shocked I can't sprint. I'm the hero, not "
     "fondue.", 8, 9, 8, 8, 8, 9, 0),
    # Quicksave before everything.
    ("★★☆☆☆ He quicksaves before every door, chest, and conversation. I "
     "have lived Tuesday 31 times and the dragon is still not the worst "
     "part.", 8, 9, 8, 8, 9, 8, 0),
    # Selling the heirloom, keeping junk: hoarding reinvented as bloodline.
    ("★☆☆☆☆ Sold my ancestral blade for 40 gold, kept 212 broken spoons "
     "'just in case.' My bloodline ends in a junk drawer.",
     9, 8, 9, 8, 10, 8, 2),
    # Cliff-jump fall-damage testing.
    ("★★☆☆☆ He jumps me off every cliff 'to see,' then reloads like "
     "gravity was a rumor. I have died for science 19 times.",
     8, 9, 8, 8, 9, 8, 0),
    # Skipping the tragic cutscene.
    ("★☆☆☆☆ He skipped my father's death cutscene, then asked why I'm "
     "crying in the boss fight. The revenge sword does not make this "
     "fine.", 8, 9, 7, 8, 8, 7, 0),
    # Crouch-walking through friendly towns.
    ("★★☆☆☆ He crouch-walks me through every friendly village, "
     "whispering past bakers like they owe us money. Stealth is not a "
     "personality.", 8, 9, 8, 8, 9, 9, 0),
    # Joke name, solemn ceremony.
    ("★☆☆☆☆ Named me xXButtKnightXx, then cried at my knighting "
     "ceremony. The king said it with a straight face. I did not.",
     9, 8, 8, 8, 9, 8, 0),
    # Grinding the same rats to overlevel.
    ("★☆☆☆☆ We killed the same 3 rats for six hours so the final boss "
     "would fear us. He didn't. I now flinch at squeaks and praise.",
     8, 9, 7, 8, 8, 8, 0),
    # Pausing mid-boss for a tutorial.
    ("★☆☆☆☆ Paused mid-boss to watch a 12-minute tutorial at 2x speed "
     "while I bled in the menu. Great research. Terrible bedside "
     "manner.", 8, 9, 8, 8, 9, 8, 0),
    # Stock potion-hoarding, kept only as the penalised control.
    ("★☆☆☆☆ He hoards 99 potions and never heals me. I died holding a "
     "pharmacy.", 6, 8, 5, 8, 9, 2, 6),
]

WEIGHTS = (3, 3, 3, 2, 2, 2)  # voice, habit, twist, rating, economy, orig.


def score(candidate):
    line, *marks, penalty = candidate
    assert "\n" not in line and 1 <= len(line) <= 199, (len(line), line)
    assert line.isascii() or all(ord(c) < 0x3000 for c in line)
    return sum(w * m for w, m in zip(WEIGHTS, marks)) - 4 * penalty


def main():
    ranked = sorted(CANDIDATES, key=score, reverse=True)
    winner = ranked[0][0]
    assert len(winner) <= 199 and "\n" not in winner
    import os
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(winner)
    print(winner)
    print(f"chars={len(winner)} candidates={len(CANDIDATES)} "
          f"winner_score={score(ranked[0])} runner_up={score(ranked[1])}")


if __name__ == "__main__":
    main()
