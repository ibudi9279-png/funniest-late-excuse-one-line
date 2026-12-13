# Build log — funniest-late-excuse-one-line

Competition: One Line: The Funniest Excuse for Being Late
Slug: u-nenkmaulana98-ops-one-line-the-funniest-excuse-for-9ed6fd64
Gate: /output/entry.txt UTF-8, 1-200 characters, not only whitespace.
Judge: funnier, more specific/absurd, more surprising/deadpan, shorter.

## Candidates drafted (stock field ideas discarded first)

Discarded as field-common: cat sat on keys, goldfish funeral, toddler hid
shoe in freezer, goose hostage, Roomba, stuck elevator, GPS reroute,
unionised alarm clock, mannequin blink contest, Uber "surprise me".

1. Bus driver Rosa returns my ex's house key from seat 14; whole bus votes
   I text her; she says no. (Strong, but the vote beat needs explaining.)
2. Dentist receptionist Priya calls my 2019 emergency contact, my ex,
   who arrives with soup; I owe him dinner.
3. Held a door at 8:11, handed a ring, best man for 23 minutes; bride
   still calls me Uncle.
4. Train conductor Pak Dedi makes me announce the delay; 214 passengers
   follow my apology account.
5. Traffic cop Budi fines me, then has me drive his mother to the clinic;
   she rates me 4 stars and keeps my number.
6. Returned a lost wallet at 7:51; Mrs. Chen feeds me, shows 312 photos
   of her son, expects me at Sunday dinner.
7. Barista Niko writes my ex's name on the cup; three strangers hold an
   intervention; I leave with a support group and no coffee.
8. Sneezed in a pharmacy, 9 strangers bless me in sequence; the last
   auntie checks my forehead and prescribes marriage.
9. Landlord changed my lock at 7:58, charges me to re-enter for the shoes
   he was already holding.
10. Held Dimas's ring at 8:09 while he proposed to Sari; he froze; she
    said yes to me. (Chosen: clearest two-second reversal, named people,
    exact time, personal stake, deadpan delivery, no stock prop.)

## Revision

First version ended on the ring still on my finger. After testing, the
closing was revised to add witnesses and a social consequence (47
coworkers filmed it; rehearsal dinner is Friday), applying the loss
lessons: layered specificity (names + exact time + exact count), a
witness reaction, a new unwanted identity, and fuller use of the
200-character budget while keeping the close short.

## Tests

- Two runs to separate temp dirs, byte-identical entry.txt.
- Gate check: single line, non-blank, within 1-200 chars, no trailing
  newline.
- Negative test: validate() rejects blank, overlong, and multi-line text.
