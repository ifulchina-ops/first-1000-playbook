"""The First $1,000 Playbook — writes the entry plan to /output/entry.txt."""

PLAN = (
    "Sell one thing: a $250 'never miss a customer' pack for local trades "
    "(plumbers, salons) — missed-call text-back, AI replies to every "
    "Google review, a booking link, live in 24 hours. Start: $0 — phone, "
    "free trials, your agent.\n\n"
    "Day 1 (today): the agent lists 300 businesses under 4.3 stars or "
    "without online booking, drafting each a 2-line pitch naming a real "
    "gap ('6 reviews unanswered').\n"
    "Days 2–3: send the pitches; call the 30 worst-rated. Expect ~295 "
    "no's — you need 4 yeses (1.3%).\n"
    "Days 4–5: collect $250 by payment link first; the agent builds and "
    "installs the pack in hours. You check it, hand over a 1-page guide.\n"
    "Days 6–7: payouts land in 1–2 days. Chase stragglers; ask buyers "
    "for referrals.\n\n"
    "Math: 4 × $250 = $1,000. Fees ≈ $30, so charge $260 or close a 5th "
    "to net $1,000. Agent researches, writes, builds; you call and "
    "collect. Avoid building before selling, discounts, custom work."
)


def main() -> None:
    assert 1 <= len(PLAN) <= 900, f"plan is {len(PLAN)} chars, cap is 900"
    assert PLAN.strip(), "plan must not be only whitespace"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PLAN)


if __name__ == "__main__":
    main()
