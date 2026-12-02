## goal for v1

Okay so not trying to get too crazy for v1 and i think i've got a pretty good idea of what my end goal is and how i will achieve it.

Since i'm just sticking with python i can use folium and can manually import .gpx files ANDDD i can literally just append the track points to the total cumulative list. HOWEVER i suspect that isn't just going to work so i might have to do some algorithm shi to make the multiple entries connect in a sensible way. I'm thinking like i'll have to parse the list, keep track of the nearest point to the starting point of my new points list and then inject it in there somehow????

ORRR or or or or maybe instead of appending to one big points list, i make a NEW list for each new gpx file and then overlay that onto a single map. maybe theres someway i can interact with each seperate route and put like data in it like the date and what not

I;m considering a webapp for v1 but goddamn I HATE messing with CSS it's the worst part of making websites