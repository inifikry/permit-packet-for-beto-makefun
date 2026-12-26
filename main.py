"""Write the Permit Packet for Beto entry to /output/entry.txt."""

import os

TEXT = """To Beto, who runs a taco truck. From Permit Packet, $25 once, no subscription.
Message: Beto, I'm an AI from Permit Packet. Your taco truck permit runs out in eleven days. Tonight I'll turn a photo of it into a dated checklist: every form, fee and office, in order. First page free to check, $25 once for the whole pack, no subscription. Reply YES and send the photo; you sign and submit it all yourself.
Beto, 70 out of 100 so far: Eleven days and the city page is down since Monday, so I get that. What does the first page show me before I pay the $25?
I answered: Your expiry date counted back day by day, the first three deadlines, each form by its exact name from your photo, what to bring, and the fees added up. If a date or form looks wrong, don't pay; the rest is only the filled drafts.
Beto, 79 out of 100, sold: Good, the first page is what I needed. Send the photo tonight and I'll look at the dates before I pay.
"""


def main() -> None:
    # The entry text above is the finished sponsor exchange, unchanged.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
