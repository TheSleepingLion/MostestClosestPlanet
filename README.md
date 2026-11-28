# MostestClosestPlanet
Some code I wrote in my first year of uni to simulate the solar system and experimentally verify the claim that Mercury is the "mostest closest" planet to Earth. Based on a CGP Grey video.

## Using VPython
All of these simulations use an interactive 3D simulation window created by VPython. 
You can zoom in and out with the scroll wheel, and right click lets you rotate around the center, although
the rotation takes a little while to get used to.

## Other useful info
This code simulates everything in natural units, where the distance between earth and the sun is set to 1AU, 
the time the Earth takes to orbit the sun is set to 1 Year etc... The distance between the Earth and the sun is actually 
about 10^14 meters, which my little laptop definitely can't stomach.

For any of these python files, if you would like to update the simulation speed, there is a conveniently named `speed_factor` 
somewhere near the top of the file which you can alter to your heart's content :)

## Project Descriptions

### ClosestPlanet.py
This script simulates the solar system and keeps track of which planet is closest to Earth. 
The code is set by default to compare distances to Earth, but on line 147 there is a setting
for which planet you want to perform the analysis on. Go nuts.

### ClosestPlanetRandomised.py
The previous script worked really well for Earth and other close planets, but isn't so greaat for the likes of Jupiter or Neptune -- 
the planets far from the sun. This is simply because those planets take so long to orbit the sun, that they start off by
"banking" loads of time really close to one of their neighbours, which makes it seem like overall their neighbour is the closest.
Of course, Jupiter would then spend half the year on the other side of the sun, exceptionally far from it's distant buddy, but you
probably closed the simulation by then! 

The solution to this was to randomise the positions of the planets around their orbits. Most of these orbital configurations
will eventaully happen some gazillion years into the future, but simulating ordinarily it'd take far too
long to actually reach it. So instead, we just "jump" in time to some random future configuration, do the math, check the closest planet and record it,
and then "jump" to another one.

So instead of simulating, for example:
1st January 2021, 2nd January 2021, 3rd January 2021 ...

We instead do something like:
9th Sept, 1986, 21st July 2641, 4th July 1AD ...

This should tend towards the desired result much faster, and comes with the added benefit of confusing
the flying flapjack out of VPython's trail renderer!
