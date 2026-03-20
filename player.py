# import things I used
import pgzrun
import random
import pygame
import time
from pgzero.keyboard import keys

# map size
WIDTH = 1000
HEIGHT = 600

#change difficulties of this game
mode = 1
def on_key_down(key):
    global mode
    if key == keys.K_1:
        mode = 0
    if key == keys.K_2:
        mode = 1
    if key == keys.K_3:
        mode = 2

# set player
player = Actor("player", pos=(500, 550))
SPAWN_X, SPAWN_Y = 500, 550
# send player back to the original place
def reset_player():
    player.pos = (SPAWN_X, SPAWN_Y)
# player have to wait for sometime when some maps change
player_move_timer = 0
def player_move():
    if player_move_timer <= 0:
        if keyboard.right:
            player.x += 3
        if keyboard.left:
            player.x -= 3
        if keyboard.up:
            player.y -= 3
        if keyboard.down:
            player.y += 3
def wait():
    global player_move_timer
    player_move_timer = 90

# collections
fire = water = ground = wind = cloud = False
# clouds
clouds = [
    Actor("cloud", pos=(100, 400)),
    Actor("cloud", pos=(800, 200))
]
# form clouds
def spawn_cloud():
    cloud = Actor("cloud")
    cloud.x = 0
    cloud.y = random.randint(200, 700)
    clouds.append(cloud)
    next_time = random.uniform(2, 3)
    clock.schedule(spawn_cloud, next_time)
clouds_started = False

# start forming fireballs
fireballs = []
FIREBALL_RADIUS = 10
def spawn_fireball():
    fireball = Actor("fireball")
    fireball.x = 0
    fireball.y = random.randint(150, 524)
    new_size = (60, 20)
    old_center = fireball.pos
    fireball._surf = pygame.transform.scale(fireball._surf, new_size)
    fireball._update_pos()
    fireball.pos = old_center
    fireball.hit_radius = FIREBALL_RADIUS
    fireballs.append(fireball)
    next_time = random.uniform(1, 10) * 0.2
    clock.schedule(spawn_fireball, next_time)

# start forming rocks
rocks = []
ROCK_RADIUS = 15
def spawn_rock():
    rock = Actor("rock")
    rock.y = 0
    rock.x = random.randint(100, 1150)
    new_size = (50, 50)
    old_center = rock.pos
    rock._surf = pygame.transform.scale(rock._surf, new_size)
    rock._update_pos()
    rock.pos = old_center
    rock.hit_radius = ROCK_RADIUS
    rocks.append(rock)
    next_time = random.uniform(1, 2)
    clock.schedule(spawn_rock, next_time)

# form pits
pits = []
def spawn_pit():
    for i in range(7):
        pit = Actor("pit")
        pit.x = random.randint(100, 1100)
        pit.y = random.randint(200, 550)
        new_size = (50, 50)
        old_center = pit.pos
        pit._surf = pygame.transform.scale(pit._surf, new_size)
        pit._update_pos()
        pit.pos = old_center
        pits.append(pit)

# form tornados
tornados = []
tornado_vel = []
def spawn_tornado():
    for i in range(3):
        tornado = Actor("tornado")
        tornado.x = random.randint(0, 900)
        tornado.y = random.randint(0, 500)
        new_size = (30, 60)
        old_center = tornado.pos
        tornado._surf = pygame.transform.scale(tornado._surf, new_size)
        tornado._update_pos()
        tornado.pos = old_center
        vx = random.choice([-2, 2]) * random.uniform(1, 2)
        vy = random.choice([-2, 2]) * random.uniform(1, 2)
        tornados.append(tornado)
        tornado_vel.append([vx, vy])

# keep forming lightnigns
lightning_traps = []
WARNING_TIME = 1.0
ACTIVE_TIME = 0.7
def spawn_lightning():
    x = random.randint(100, 900)
    y = random.randint(150, 500)

    warning_actor = Actor("warning")
    warning_actor._surf = pygame.transform.scale(warning_actor._surf, (80, 80))
    warning_actor.pos = (x, y)
    warning_actor._update_pos()

    lightning_actor = Actor("lightning")
    lightning_actor._surf = pygame.transform.scale(lightning_actor._surf, (80, 300))
    lightning_offset = (-35, -200)
    lightning_actor.pos = (x + lightning_offset[0], y + lightning_offset[1])
    lightning_actor._update_pos()

    explosion_actor = Actor("explosion")
    explosion_actor._surf = pygame.transform.scale(explosion_actor._surf, (60, 60))
    explosion_actor.pos = (x, y + lightning_actor.height // 2)
    explosion_offset = (65, -160)
    explosion_actor.pos = (x + explosion_offset[0], y + lightning_actor.height // 2 + explosion_offset[1])
    explosion_actor._update_pos()

    initial_wait = random.uniform(0.5, 2.0)

    trap = {
        "warning_actor": warning_actor,
        "lightning_actor": lightning_actor,
        "explosion_actor": explosion_actor,
        "state": "waiting",  # waiting -> warning -> active -> done
        "timer": initial_wait
    }

    lightning_traps.append(trap)
# set ice maps
TILE = 70

ICON = 0
GROUND = 1
WALL = 2
ice_map = [
    [2,2,2,0,2,0,0,0,0,2,2,2,2,2],
    [2,0,0,0,2,0,2,2,0,0,0,0,0,2],
    [2,0,2,0,0,0,0,2,0,2,2,2,0,2],
    [2,0,2,2,2,2,0,0,0,0,2,0,0,2],
    [2,2,0,0,2,0,0,0,2,2,2,0,2,2],
]
# change maps with mode
def load_ice_map():
    global ice_map
    if mode == 0:
        ice_map = [
            [2,2,2,2,2,2,0,0,0,2,2,2,2,2],
            [2,0,0,0,0,0,0,2,0,0,0,0,0,2],
            [2,0,2,2,2,2,2,2,2,2,2,2,0,2],
            [2,0,0,0,0,0,0,2,0,0,0,0,0,2],
            [2,2,2,2,2,2,0,0,0,2,2,2,2,2],
        ]
    if mode == 1:
        ice_map = [
            [2,2,2,0,2,0,0,0,0,2,2,2,2,2],
            [2,0,0,0,2,0,2,2,0,0,0,0,0,2],
            [2,0,2,0,0,0,0,2,0,2,2,2,0,2],
            [2,0,2,2,2,2,0,0,0,0,2,0,0,2],
            [2,2,0,0,2,0,0,0,2,2,2,0,2,2],
        ]
    if mode == 2:
        ice_map = [
            [2,2,0,2,2,2,2,2,2,2,2,2,2,2],
            [2,0,0,2,0,0,0,2,0,0,2,0,0,2],
            [2,0,0,0,0,2,0,0,0,0,0,2,0,2],
            [2,0,2,0,0,0,0,0,2,0,0,0,2,0],
            [2,2,2,2,2,2,2,2,2,2,2,0,2,2],
        ]
MAP_TOP = 150
sliding = False
dx = 0
dy = 0
SPEED = 4
# form the map
def get_tile(px, py):
    load_ice_map()
    col = int(px // TILE)
    row = int((py - MAP_TOP) // TILE)
    if row < 0 or row >= len(ice_map) or col < 0 or col >= len(ice_map[0]):
        return GROUND
    return ice_map[row][col]
 # kind of ground in ice map
def is_ice(px, py):
    return get_tile(px, py) == ICON

def is_wall(px, py):
    return get_tile(px, py) == WALL

def is_ground(px, py):
    return get_tile(px, py) == GROUND
# check if on ice
def on_ice():
    corners = [
        (player.left, player.top),
        (player.right, player.top),
        (player.left, player.bottom),
        (player.right, player.bottom)
    ]
    return any(get_tile(x, y) == 0 for x, y in corners)
# check if hit wall
def hit_wall():
    left_top = get_tile(player.left, player.top) == 2
    right_top = get_tile(player.right, player.top) == 2
    left_bottom = get_tile(player.left, player.bottom) == 2
    right_bottom = get_tile(player.right, player.bottom) == 2
    return left_top, right_top, left_bottom, right_bottom
# do the actives in ice map
def update_ice_movement():
    global sliding, dx, dy
    # move player out of wall and end sliding
    left_top, right_top, left_bottom, right_bottom = hit_wall()
    if left_top or right_top or left_bottom or right_bottom:
        sliding = False
        if left_top:
            player.x += 2
            player.y += 2
        if right_top:
            player.x -= 2
            player.y += 2
        if left_bottom:
            player.x += 2
            player.y -= 2
        if right_bottom:
            player.x -= 2
            player.y -= 2
    # when sliding
    elif sliding:
        if not on_ice():
            sliding = False
            dx = 0
            dy = 0
        else:
            player.x += dx
            player.y += dy
    # not sliding
    else:
        if on_ice():
            if keyboard.left:
                dx, dy = -SPEED, 0
                sliding = True
            elif keyboard.right:
                dx, dy = SPEED, 0
                sliding = True
            elif keyboard.up:
                dx, dy = 0, -SPEED
                sliding = True
            elif keyboard.down:
                dx, dy = 0, SPEED
                sliding = True
        else:
            player_move()

#map information
main_map = "main"
map_fire = "fire"
map_water = "water"
map_ground = "ground"
map_wind = "wind"
map_lightning = "lightning"
map_final = "final"
map_end = "end"
current_map = main_map
# set picture of animals and final
phoenix = Actor("phoenix")
whale = Actor("whale")
turtle = Actor("turtle")
swallow = Actor("swallow")
stag = Actor("stag")
stage = Actor("stage")
winner = Actor("winner")
sheep = Actor("sheep")
cow = Actor("cow")
people = Actor("people")
horse = Actor("horse")
chicken = Actor("chicken")
# adress of animals
winner.pos = (500, 300)
sheep.pos = (800, 135)
cow.pos = (423, 563)
people.pos = (143, 439)
chicken.pos = (828, 532)
horse.pos = (214, 142)
# if special animal collected and visible
for animal in [phoenix, whale, turtle, swallow, stag]:
    animal.visible = False
stage.visible = False
# set the place of animals and pictures
stage.pos = (500, 70)
animal_positions = {
    phoenix: {map_fire: (500, 70), main_map: (100, 100)},
    whale: {map_water: (500, 70), main_map: (100, 500)},
    turtle: {map_ground: (500, 70), main_map: (900, 500)},
    swallow: {map_wind: (500, 70), main_map: (900, 100)},
    stag: {map_lightning: (500, 70), main_map: (500, 300)},
}
# show the adress of animal to each map
def update_animals():
    # in the initial map
    if current_map == main_map:
        if not fire:
            phoenix.visible = True
            phoenix.pos = animal_positions[phoenix][main_map]
        else:
            phoenix.visible = False

        if not water:
            whale.visible = True
            whale.pos = animal_positions[whale][main_map]
        else:
            whale.visible = False

        if not ground:
            turtle.visible = True
            turtle.pos = animal_positions[turtle][main_map]
        else:
            turtle.visible = False

        if not wind:
            swallow.visible = True
            swallow.pos = animal_positions[swallow][main_map]
        else:
            swallow.visible = False

        if not cloud:
            stag.visible = True
            stag.pos = animal_positions[stag][main_map]
        else:
            stag.visible = False
    # in each different map
    else:
        if current_map == map_fire:
            phoenix.visible = not fire
            if phoenix.visible:
                phoenix.pos = animal_positions[phoenix][map_fire]
        else:
            phoenix.visible = False

        if current_map == map_water:
            whale.visible = not water
            if whale.visible:
                whale.pos = animal_positions[whale][map_water]
        else:
            whale.visible = False

        if current_map == map_ground:
            turtle.visible = not ground
            if turtle.visible:
                turtle.pos = animal_positions[turtle][map_ground]
        else:
            turtle.visible = False

        if current_map == map_wind:
            swallow.visible = not wind
            if swallow.visible:
                swallow.pos = animal_positions[swallow][map_wind]
        else:
            swallow.visible = False

        if current_map == map_lightning:
            stag.visible = not cloud
            if stag.visible:
                stag.pos = animal_positions[stag][map_lightning]
        else:
            stag.visible = False

# map coding and attack forms
current_traps = []
def switch_map(new_map):
    global current_map, fireballs, rocks, pits, tornados, tornado_vel, lightning_traps
    # clean all attacks
    clock.unschedule(spawn_fireball)
    fireballs.clear()
    clock.unschedule(spawn_rock)
    rocks.clear()
    pits.clear()
    tornados.clear()
    tornado_vel.clear()
    lightning_traps.clear()
    current_traps.clear()
    current_map = new_map
    update_animals()
    # form attack on maps with different mode
    if current_map == map_fire:
        if mode == 0:
            spawn_fireball()
            spawn_fireball()
        if mode == 1:
            for i in range(4):
                spawn_fireball()
        if mode == 2:
            for i in range(7):
                spawn_fireball()
    elif current_map == map_ground:
        if mode == 0:
            spawn_rock()
            spawn_pit()
        if mode == 1:
            for i in range(3):
                spawn_rock()
            spawn_pit()
            spawn_pit()
        if mode == 2:
            for i in range(6):
                spawn_rock()
            spawn_pit()
            spawn_pit()
            spawn_pit()
    elif current_map == map_lightning:
        if mode == 0:
            for i in range(10):
                spawn_lightning()
        if mode == 1:
            for i in range(20):
                spawn_lightning()
        if mode == 2:
            for i in range(40):
                spawn_lightning()
    elif current_map == map_wind:
        if mode == 0:
            spawn_tornado()
        if mode == 1:
            for i in range(3):
                spawn_tornado()
        if mode == 2:
            for i in range(7):
                spawn_tornado()
    elif current_map == map_water:
        load_ice_map()
    elif current_map == map_final:
        if mode == 0:
            spawn_fireball()
            spawn_rock()
            spawn_pit()
            spawn_tornado
            for i in range(5):
                spawn_lightning()
        if mode == 1:
            spawn_fireball()
            spawn_fireball()
            spawn_rock()
            spawn_rock()
            spawn_pit()
            spawn_tornado()
            spawn_tornado()
            for i in range(10):
                spawn_lightning()
        if mode == 2:
            for i in range(3):
                spawn_fireball()
                spawn_rock()
                spawn_tornado()
            spawn_pit()
            spawn_pit()
            for i in range(20):
                spawn_lightning()
# coding of animal collection
def check_animal_collisions():
    global current_map, fire, water, ground, wind, cloud, clouds_started
    # trans to each map of animals
    if current_map == main_map:
        if phoenix.visible and player.colliderect(phoenix):
            switch_map(map_fire)
            reset_player()
            wait()
        if whale.visible and player.colliderect(whale):
            switch_map(map_water)
            reset_player()
        if turtle.visible and player.colliderect(turtle):
            switch_map(map_ground)
            reset_player()
            wait()
        if swallow.visible and player.colliderect(swallow):
            switch_map(map_wind)
            reset_player()
        if stag.visible and player.colliderect(stag):
            switch_map(map_lightning)
            reset_player()
            wait()
    # collected animal and return to main map
    else:
        if current_map == map_fire and phoenix.visible and player.colliderect(phoenix):
            fire = True
            phoenix.visible = False
            switch_map(main_map)
            reset_player()

        if current_map == map_water and whale.visible and player.colliderect(whale):
            water = True
            whale.visible = False
            switch_map(main_map)
            reset_player()

        if current_map == map_ground and turtle.visible and player.colliderect(turtle):
            ground = True
            turtle.visible = False
            switch_map(main_map)
            reset_player()

        if current_map == map_wind and swallow.visible and player.colliderect(swallow):
            wind = True
            swallow.visible = False
            switch_map(main_map)
            reset_player()

        if current_map == map_lightning and stag.visible and player.colliderect(stag):
            cloud = True
            stag.visible = False
            switch_map(main_map)
            reset_player()
    # start cloud form
    if wind and cloud and not clouds_started:
        spawn_cloud()
        clouds_started = True
    # all collected and final place visible
    if fire and water and ground and wind and cloud:
        stage.visible = True
        if current_map == map_final and stage.visible and player.colliderect(stage):
            switch_map(map_end)
            reset_player()
        if stage.visible and player.colliderect(stage):
            switch_map(map_final)
            reset_player()
            wait()

def draw():
    screen.clear()
    # draw the background with differnet collections
    if water and ground:
        screen.blit("grass_day" if fire else "grass_night", (0, 0))
        screen.blit("grass_day" if fire else "grass_night", (500, 0))
        screen.blit("grass_day" if fire else "grass_night", (0, 300))
        screen.blit("grass_day" if fire else "grass_night", (500, 300))
    elif water:
        screen.blit("sea_day" if fire else "sea_night", (0, 0))
        screen.blit("sea_day" if fire else "sea_night", (500, 0))
        screen.blit("sea_day" if fire else "sea_night", (0, 300))
        screen.blit("sea_day" if fire else "sea_night", (500, 300))
    elif ground:
        screen.blit("ground_day" if fire else "ground_night", (0, 0))
        screen.blit("ground_day" if fire else "ground_night", (500, 0))
        screen.blit("ground_day" if fire else "ground_night", (0, 300))
        screen.blit("ground_day" if fire else "ground_night", (500, 300))
    if fire:
        screen.blit("sun", (-50, -100))
    # draw the ice map in map water
    if current_map == map_water:
        for r, row in enumerate(ice_map):
            for c, tile in enumerate(row):
                x = c * TILE
                y = MAP_TOP + r * TILE
                if tile == 0:
                    screen.blit("ice", (x, y))
                else:
                    screen.blit("wall", (x, y))
    # draw animals and other picture
    for animal in [phoenix, whale, turtle, swallow, stag]:
        if animal.visible:
            animal.draw()
    if stage.visible and current_map in [main_map, map_final]:
        stage.draw()
    if current_map == map_end:
        winner.draw()
        sheep.draw()
        cow.draw()
        people.draw()
        chicken.draw()
        horse.draw()
    #draw player
    player.draw()
    # draw the attack
    for pit in pits:
        pit.draw()
    for fb in fireballs:
        fb.draw()
    for rock in rocks:
        rock.draw()
    for tor in tornados:
        tor.draw()
    for trap in lightning_traps:
        if trap["state"] == "warning":
            trap["warning_actor"].draw()
        elif trap["state"] == "active":
            trap["explosion_actor"].draw()
            trap["lightning_actor"].draw()
    # draw clouds so it hide attacks
    if cloud is True:
        for cl in clouds:
            cl.draw()

def update():
    # put player to the original place
    if keyboard.space:
        reset_player()
    # form animal
    update_animals()
    # set moves in different maps
    global player_move_timer
    if current_map == map_water:
        update_ice_movement()
    else:
        player_move()
    # reduce player's initial waiting in some maps
    if player_move_timer > 0:
        player_move_timer -= 1
    # set cloud moves
    if wind is True:
        for cl in clouds[:]:
            cl.x += 5
            if cl.x > 1300:
                clouds.remove(cl)
    # set fireball moves and attack
    for fb in fireballs[:]:
        fb.x += 7
        if fb.colliderect(player):
            reset_player()
        if fb.x > 1200:
            fireballs.remove(fb)
    # set rock moves and attack
    for rock in rocks[:]:
        rock.y += 2
        if rock.colliderect(player):
            reset_player()
        if rock.y > 900:
            rocks.remove(rock)
    # set pit attack
    for pit in pits[:]:
        if pit.colliderect(player):
            reset_player()
    # set tornados moving and attack
    for i in range(len(tornados)):
        tor = tornados[i]
        vx, vy = tornado_vel[i]
        vx += random.uniform(-1, 1) * 0.05
        vy += random.uniform(-1, 1) * 0.05
        tor.x += vx
        tor.y += vy
        if tor.left < 0 or tor.right > WIDTH:
            vx *= -1
        if tor.top < 0 or tor.bottom > HEIGHT:
            vy *= -1
        tornado_vel[i] = [vx, vy]
        if tor.colliderect(player):
            reset_player()
    # set lightning form and only attack with explotion
    for trap in lightning_traps:
        trap["timer"] -= 1/60
        if trap["state"] == "waiting":
            if trap["timer"] <= 0:
                trap["state"] = "warning"
                trap["timer"] = WARNING_TIME
        elif trap["state"] == "warning":
            if trap["timer"] <= 0:
                trap["state"] = "active"
                trap["timer"] = ACTIVE_TIME
        elif trap["state"] == "active":
            if trap["timer"] <= 0:
                trap["state"] = "done"
                lightning_traps.remove(trap)
                spawn_lightning()
            if trap["explosion_actor"].colliderect(player):
                reset_player()
    # do the work with animal collisions
    check_animal_collisions()
    # return to the main map
    if player.y > 650:
        switch_map(main_map)
        reset_player()

pgzrun.go()
