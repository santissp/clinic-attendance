# Soccer clinic attendance

A small project about organizing weekend soccer clinics. Signups alone don't
tell you how many people actually show up; attendance can help with planning
field space and the number of volunteers needed.

There are two sample files, one for the sessions and another for registrations.
The participant IDs and attendance numbers are fictional. A 1 means someone
attended and a 0 means they didn't.

Run `python3 attendance.py`. The query joins the tables and includes all
sessions, even ones with no signups. It shows how many people registered, how
many attended, the number of unused spots and the percentage of registrants
who came. The percentage is blank if nobody registered.

Sunday morning is full in the sample. Saturday afternoon has four unused
spots. I'd look at a few more weekends before deciding whether to change the
schedule or move volunteers around.
