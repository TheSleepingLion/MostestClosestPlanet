import vpython as vp
from math import *
import time as t
import random

#todo make a slider for time controls

dt = 0.1
time = 0
speed_factor = 2





class Planet:
    def __init__(self, name, initial_x, initial_y, color, size, dt, initialise_randomly=False):

        self.name = name
        self.planets = None
        self.line_to_closest_planet = None
        self.planet = vp.sphere(radius=size,
                          color=color,
                          pos=vp.vector(initial_x, initial_y, 0),
                          make_trail=True, trail_width=size/5)

        #now install the label
        self.nametag = vp.label(pos=self.planet.pos, text=name, yoffset=20)

        self.distance = sqrt(initial_x**2 + initial_y**2)
        #use kepler's laws to calculate period
        self.period = self.distance**(3/2)

        #set up angular coords
        self.angular_speed = 2*pi / self.period * dt
        self.dt = dt

        #if we aren't using the randomisation protocol, find our starting angle and go from there
        if not initialise_randomly:
            self.theta = self.findTheta(initial_x, initial_y)
        else:
            self.theta = random.uniform(0, 2*pi)
            self.renderPosition() #ensures that earth is at its random position on frame 1

            #we now need to fix the trailing issues, so clear the trail
            self.planet.clear_trail()

    #function which finds the polar coordinate from some set of coords, assuming the x-axis is theta=0
    def findTheta(self, x, y):
        #first, catch the exception where the starting position is on the y-axis
        if y != 0 and x == 0:
            return pi/2

        theta = atan2(y, x) #atan 2 gives the correct quadrant

        return theta


    #function to move the planet by 1 frame
    def updatePos(self):
        #first increase theta by the angular speed
        self.theta += self.angular_speed * self.dt

        #reduce it if it's over 2pi
        if self.theta >= 2*pi:
            self.theta -= 2*pi


        #then update the position vector and move the nametag accordingly
        self.renderPosition()

    def renderPosition(self):
        self.planet.pos = self.distance * vp.vector(cos(self.theta), sin(self.theta), 0)
        self.nametag.pos = self.planet.pos

    #set things up to find the planets
    def initialiseClosestPlanetProtocol(self, planets):

        #first, get a list of all the *other* planets in the solar system
        self.planets = [planet for planet in planets if planet.name != self.name]


        #now we need to set up a data structure to store the results. We'll make a dictionary using the names of all of the planets in this list
        planet_names = [planet.name for planet in self.planets]
        self.closestPlanets = dict.fromkeys(planet_names, 0) #starts the planets off with a default value of 0
        # print(self.closestPlanets)

    def findClosestPlanet(self, planets):  #!
        #remove self from list
        #if it's the first time we're finding the closest planet
        if self.planets == None:  #assume the number of planets never changes
            self.initialiseClosestPlanetProtocol(planets)

        #check the distance to each planet, and find the shortest one
        #loop through each planet
        distances = []
        for planet in self.planets:
            distance = vp.mag(planet.planet.pos - self.planet.pos) #find the distance between that planet and us
            distances.append(distance)

        #find the object of the closest planet
        closest_value = min(distances)
        closest_planet = self.planets[distances.index(closest_value)]

        #increment the stored number by 1
        self.closestPlanets[closest_planet.name] += 1

        #now draw a line between earth and the closest planet

        if self.line_to_closest_planet != None:
            self.line_to_closest_planet.pos = self.planet.pos
            self.line_to_closest_planet.axis = (closest_planet.planet.pos - self.planet.pos)

        else:
            self.line_to_closest_planet = vp.arrow(pos = self.planet.pos,  #start at own position
                                                   axis = (closest_planet.planet.pos - self.planet.pos),
                                                   round=True,
                                                   headlength=0.001, #these values must be non-zero or they get excepted, so just make them stupidly small
                                                   headwidth=0.001,
                                                   shaftwidth=0.01,
                                                   opacity=0.8,
                                                   )

#set up the canvas
vp.scene.width = 1265
vp.scene.height = 500
vp.scene.title = "Our Solar System"
vp.scene.caption = "\n"
closest_planet_text = vp.wtext()

#set up the solar system
sun = vp.sphere(radius = 0.1,
                color=vp.color.yellow,
                pos=vp.vector(0, 0, 0))
mercury = Planet("Mercury", 0.39, 0, vp.color.red, 0.0001, dt, True)
venus = Planet("Venus", 0.72, 0, vp.color.red, 0.0009, dt, True)
earth = Planet("Earth", 1, 0, vp.color.red, 0.0009, dt, True)
mars = Planet("Mars", 1.524, 0, vp.color.red, 0.0005, dt, True)
jupiter = Planet("Jupiter", 5.2, 0, vp.color.red, 0.01, dt, True)
saturn = Planet("Saturn", 9.57, 0, vp.color.red, 0.01, dt, True)
uranus = Planet("Uranus", 20, 0, vp.color.red, 0.004, dt, True)
neptune = Planet("Neptune", 30, 0, vp.color.red, 0.0035, dt, True)


planets = [mercury, venus, earth, mars, jupiter, saturn, uranus, neptune]

planet_in_question = planets[2]
planet_in_question.planet.color = vp.color.cyan
planet_in_question.planet.trail_color = vp.color.cyan

while True:
    #run the simulation
    vp.rate(speed_factor/dt)

    #move all the planets
    for planet in planets:
        planet.updatePos()


    #run this for whichever planet we want to perform the analysis on
    planet_in_question.findClosestPlanet(planets)

    #some code to display the closest planet
    closest_planet_text.text = f'Mostest Closest Planet to {planet_in_question.name} = {max(planet_in_question.closestPlanets, key=planet_in_question.closestPlanets.get)} \n\n'

    # print(earth.closestPlanets)

    #we now want to graph