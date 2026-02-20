import random 
import time 
import math 
import pygame 
import sys 
pygame.init()
pygame.mixer.init()
pygame.mixer.set_num_channels(8) 
pygame.font.init() 
clock = pygame.time.Clock() 
 
clock.tick(60) 

try:
    orc_battle_cry = pygame.mixer.Sound("Audio/SFX/Orcs/Orc Battle Cry.wav")
    orc_wounded_1 = pygame.mixer.Sound("Audio/SFX/Orcs/Orc Wounded 1.wav")
    orc_wounded_2 = pygame.mixer.Sound("Audio/SFX/Orcs/Orc Wounded 2.wav")
    orc_wounded_3 = pygame.mixer.Sound("Audio/SFX/Orcs/Orc Wounded 3.wav")
    orc_death = pygame.mixer.Sound("Audio/SFX/Orcs/Orc Death.wav")
    
    vamp_battle_cry = pygame.mixer.Sound("Audio/SFX/Vampires/Vampire War Cry.wav")
    vamp_wounded_1 = pygame.mixer.Sound("Audio/SFX/Vampires/Vampire Wounded 1.wav")
    vamp_wounded_2 = pygame.mixer.Sound("Audio/SFX/Vampires/Vampire Wounded 2.wav")
    vamp_wounded_3 = pygame.mixer.Sound("Audio/SFX/Vampires/Vampire Wounded 3.wav")
    vamp_death = pygame.mixer.Sound("Audio/SFX/Vampires/Vampire_Death.wav")
except:
    print("Some sounds failed to load")
     
BLACK = (0, 0, 0) 
WHITE = (255, 255, 255) 
 
menu_surface = pygame.Surface((550, 400)) 
menu_surface.set_colorkey(BLACK) 
menu_surface.set_alpha(255) 

def time_():
    start_time = pygame.time.get_ticks()
    while pygame.time.get_ticks() - start_time < 2000:
        clock.tick(60)

def time1():
    start_time = pygame.time.get_ticks()
    while pygame.time.get_ticks() - start_time < 500:
        pygame.time.wait(10)
        
class UIPanel: 

    def __init__(self, x, y, width, height, title): 
        self.rect = pygame.Rect(x, y, width, height) 
        self.title = title 
        self.elements = [] 

    def add_text(self, font, text, color, pos): 
        y_offset = pos 
        self.elements.append({ 
            "type": "text",
            "text": text,
            "color": color,
            "y": y_offset 
        }) 

    def draw(self, screen, font): 
        pygame.draw.rect(screen, WHITE, self.rect, 2) 
        for element in self.elements: 
            if element["type"] == "text": 
                text_surface = font.render(element["text"], True, element["color"]) 
                x = self.rect.x + 10 
                y = self.rect.y + element["y"] 
                screen.blit(text_surface, (x, y)) 
 
    def clear(self): 
        self.elements = [] 
        screen.fill(BLACK, self.rect) 

 
def spawn(enemy):
    o_spawn_variety_x = random.randint(15, 220)
    o_spawn_variety_y = 145
    v_spawn_variety_x = random.randint(15, 290)
    v_spawn_variety_y = random.randint(115, 175)
    if "orc" in enemy.name.lower():  # Orc is 318*280, 38 
        try: 
            orc_battle_cry.play()
            sprite = pygame.image.load("Sprites/LeafyisHere.png") 
            sprite = pygame.transform.scale(sprite, (320, 320)) 
            sprite.set_colorkey(WHITE) 
            screen.blit(sprite, (o_spawn_variety_x, o_spawn_variety_y)) 
        except Exception as e: 
            print(f"Error loading orc sprite: {e}") 
    else:  # Vampire, px ratio is 240*360, 512 
        try: 
            vamp_battle_cry.play() 
            sprite1 = pygame.image.load("Sprites/Asmongold.png") 
            sprite1 = pygame.transform.scale(sprite1, (200, 340)) 
            screen.blit(sprite1, (v_spawn_variety_x, v_spawn_variety_y)) 
        except pygame.error: 
            pass 


font_menu = pygame.font.Font(None, 20)  

 
def attack_menu(screen, player, current_floor, current_background, menu_surface, WHITE): 
    menu_surface.fill((0, 0, 0)) 
    combat_log = UIPanel(x=540, y=0, width=160, height=540, title="combat_log") 
    font_menu = pygame.font.Font(None, 20)
    sword1 = pygame.image.load("Sprites/Broken Sword.jpg") 
    sword1_rect = sword1.get_rect(topright=(697, 50))
    combat_log.add_text(font_menu, f"Heretic:", WHITE, 230) 
    combat_log.add_text(font_menu, f"{player_name}", WHITE, 250)
    combat_log.add_text(font_menu, f"Age: {player.age}", WHITE, 270)
    combat_log.add_text(font_menu, f"Alignment:", WHITE, 290) 
    combat_log.add_text(font_menu, f"{player_faction}", WHITE, 310)
    combat_log.add_text(font_menu, f"HP: {player.hp}", WHITE, 330) 
    combat_log.add_text(font_menu, f"ATK: {player.attack}", WHITE, 350) 
    combat_log.add_text(font_menu, f"XP: {player.xp}/{player.xp_to_next_level}", WHITE, 370) 
    combat_log.add_text(font_menu, f"Level: {player.level}", WHITE, 390) 
    combat_log.add_text(font_menu, "--- FIGHT ---", WHITE, 450) 
    combat_log.add_text(font_menu, "1. Sword Magic", WHITE, 470) 
    combat_log.add_text(font_menu, "2. Block Blade", WHITE, 490) 
    combat_log.add_text(font_menu, "What Will You Do?", WHITE, 510) 
    protagkun = pygame.image.load("Sprites/Protag-kun.png") 
    protagkun = pygame.transform.scale(protagkun, (160, 160)) 
    protagkun_rect = protagkun.get_rect(bottomright=(700, 700)) 
    combat_log.add_text(font_menu, f"Floor: {current_floor}", WHITE, 420) 
     
    combat_log.draw(screen, font_menu) 
    screen.blit(protagkun, protagkun_rect) 
    screen.blit(sword1, sword1_rect)
    screen.blit(current_background, (0, 0)) 
    screen.blit(menu_surface, (0, 0)) 
 
    pygame.display.update() 
 
def player_attack(player, enemy, screen, current_background, WHITE, BLACK): 
    combat_log = UIPanel(x=5, y=575, width=538, height=120, title="combat_log")
    choosing = True 
    while choosing: 
        for event in pygame.event.get(): 
            if event.type == pygame.QUIT: 
                pygame.quit() 
                sys.exit() 
             
            if event.type == pygame.KEYDOWN: 
                if event.key == pygame.K_1: 
                    roll = random.random() 
                     
                    if roll < 0.30: 
                        attack = 0 
                        combat_log.add_text(font_menu, "Your inexperienced swordsmanship is challenged by this mighty foe!", WHITE, 100) 
    
                        combat_log.add_text(font_menu, f"You deal {attack} damage to {enemy.name}!", WHITE, 80) 
                        combat_log.draw(screen, font_menu) 
                        pygame.display.update() 
                        time_()
                        combat_log.clear() 
                        pygame.display.update() 
                        choosing = False 
                          
                    elif roll < 0.30 + player.crit_rate and "orc" in enemy.name.lower(): 
                        orc_wounded_2.play() 
                        bonus = float(player.attack * player.crit_boost) 
                        attack = player.attack + bonus 
                        combat_log.add_text(font_menu, f"Your blade strikes with the heat of a thousand suns!", WHITE, 100) 
                         
                        combat_log.add_text(font_menu, f"You deal {attack} damage to {enemy.name}!", WHITE, 80) 
                        combat_log.draw(screen, font_menu) 
                        pygame.display.update() 
  
                        time_() 
                        combat_log.clear() 
                        pygame.display.update() 
                        choosing = False 
                     
                    elif roll < 0.30 + player.crit_rate and "vampire" in enemy.name.lower(): 
                        vamp_wounded_1.play() 
                         
                        bonus = float(player.attack * player.crit_boost) 
                        attack = player.attack + bonus 
                        combat_log.add_text(font_menu, f"Your blade strikes with the heat of a thousand suns!", WHITE, 100)  
                        combat_log.add_text(font_menu, f"You deal {attack} damage to {enemy.name}!", WHITE, 80) 
                        combat_log.draw(screen, font_menu) 
                        pygame.display.update() 
 
                        time_()
                        combat_log.clear() 
                        pygame.display.update() 
                        choosing = False 
                         
                    elif roll > 0.30: 
                        if "orc" in enemy.name.lower(): 
                            try: 
                                orc_sounds = [ 
                                orc_wounded_1,
                                orc_wounded_3
                                ]    
                                sound = random.choice(orc_sounds)  
                                sound.play() 
                            except Exception as e: 
                                print(f"Error loading orc audio: {e}") 
 
                        elif roll > 0.30 and "vampire" in enemy.name.lower(): 
                            try: 
                                vamp_sounds = [ 
                                vamp_wounded_2,
                                vamp_wounded_3 
                                ] 
                                sound = random.choice(vamp_sounds) 
                                sound.play() 
                            except Exception as e: 
                                print(f"Error loading vampire audio: {e}") 
                        
                        attack = player.attack 
                        combat_log.add_text(font_menu, "Your blade flows with powerful mana!", WHITE, 100) 
                 
                        combat_log.add_text(font_menu, f"You deal {attack} damage to {enemy.name}!", WHITE, 80) 
                        combat_log.draw(screen, font_menu) 
                        pygame.display.update() 
                         
                        time_()
                        combat_log.clear() 
                        pygame.display.update() 
                        choosing = False 
                         
                    enemy.hp -= attack 
                    enemy.hp = max(enemy.hp, 0) 
                     
                elif event.key == pygame.K_2: 
                    roll1 = random.random() 
                    defend = int(enemy.attack * 0.5) 
                     
                    if roll1 < 0.30: 
                        defend = enemy.attack * 1 
                        combat_log.add_text(font_menu, "The magic fails you due to months of disease and fatigue!", WHITE, 100) 
 
                        combat_log.add_text(font_menu, f"You take {defend} damage!", WHITE, 80) 
                        combat_log.draw(screen, font_menu) 
                        pygame.display.update() 
                        time_()
                        combat_log.clear() 
                        pygame.display.update() 
                        choosing = True 
                    else: 
                        combat_log.add_text(font_menu, "Gilgamesh graces you by strengthening your defense for a turn!", WHITE, 100) 
                        combat_log.add_text(font_menu, f"You take {defend} damage!", WHITE, 80) 
                        combat_log.draw(screen, font_menu) 
                        pygame.display.update() 
                        time_()
                        combat_log.clear() 
                        pygame.display.update() 
                        choosing = True 
                 
                    player.hp -= defend 
                    player.hp = max(player.hp, 0)          

 
class Enemy: 

    def __init__(self, name, hp, attack, xp_reward, sprite): 
        self.name = name 
        self.hp = hp 
        self.max_hp = hp 
        self.attack = attack 
        self.xp_reward = xp_reward 
        self.sprite = None 

         
class Player: 

    def __init__(self, user, faction, age): 
        self.user = user 
        self.faction = faction
        self.age = age
        
        age_offset = self.age - 23  # Negative if younger, positive if older
        
        self.hp = faction.health - (age_offset * 2.5)
        self.max_hp = self.hp
        self.crit_boost = faction.crit_boost + (age_offset * 0.01)
        self.crit_rate = faction.crit_rate - (age_offset * 0.01)
        self.attack = faction.attack + (age_offset * 0.25) 
        self.xp = 0 
        self.level = 1 
        self.xp_to_next_level = 40 
        self.floor = 101
         
    def progression(self): 
        self.floor -= 1 
        current_floor = self.floor 
        return current_floor 
 
    def gain_xp(self, amount, font_menu): 
        self.xp += amount 
             
    def level_up(self): 
        self.xp -= self.xp_to_next_level 
        self.level += 1 
        self.xp_to_next_level += 20 
     
        self.max_hp += 10 
        self.hp += 5 
        self.attack += 0.5  # CRITICAL - you need damage scaling or fights take forever 
        self.crit_rate += 0.005 
         
        if random.random() < 0.50: 
            heal_amount = int(self.max_hp * 0.70) 
            self.hp = min(self.hp + heal_amount, self.max_hp) 
             
            heal1 = font_menu.render(f"Pick yourself up, soldier, the 'gods' have taken pity.", True, WHITE)
            heal2 = font_menu.render(f"Healed {heal_amount} HP.", True, WHITE)
            heal3 = font_menu.render("You live... You live to see Azure another day!", True, WHITE) 
            screen.blit(heal1, (30, 630))
            screen.blit(heal2, (30, 650))
            screen.blit(heal3, (30, 670))  
        else: 
            heal4 = font_menu.render("The gods remain silent...", True, WHITE) 
            screen.blit(heal4, (30, 630)) 

     
class Faction: 

    def __init__(self, name, health, crit_boost, crit_rate, attack): 
        self.name = name 
        self.health = health 
        self.crit_boost = crit_boost 
        self.crit_rate = crit_rate 
        self.attack = attack 

 
# Myer, Haruh, In'shur 
def factions(): 
    return { 
        "Lagash": Faction("Lagash", 80, 0.25, 0.20, 5),
        "Akkad": Faction("Akkad", 65, 0.20, 0.15, 7),
        "Ishin": Faction("Ishin", 105, 0.35, 0.25, 4) 
    } 

 
def faction_lore(): 
    return { 
        "Lagash": [ 
            "The opportunistic Lagashi",
            "A proud bunch - calm, persistent, but aggressive.",
            "They may not succeed the first time,",
            "but they will keep trying until they do.",
            "Born out of destitution during the Dehû-Adanu,",
            "a socialist republic celebrating human perseverance." 
        ],
        "Akkad": [ 
            "The hotheaded Akkads",
            "A swift and aggressive faction - boisterous and loud.",
            "They are disliked by anything with ears.",
            "Born out of defectors of Ur-Sagikal,",
            "desert-living worshippers of",
            "Nammu God Marduk Juriunn." 
        ],
        "Ishin": [ 
            "The stoic Ishinim",
            "The gentle giants -",
            "Calm, warm, persistent, quiet by nature.",
            "It is rumored that they worshipped",
            "Sun God Ud-Mu before Anu came to power,",
            "due to their warm nature, seeming",
            "nigh omnipresence and peaceful demeanor." 
        ] 
    } 

 
def cal(hp, attack):
    return round((hp * attack) ** 0.5) 

     
def enemy_types(): 
    orcs = [ 
        ("Big Orc", 20, 8),
        ("Buff Orc", 24, 10),
        ("Stocky Orc", 21, 12),
        ("Common Orc", 18, 8),
        ("Ashtur (Divine Orc)", 30, 15) 
    ] 
 
    vamps = [ 
        ("Creepy Vampire", 14, 8),
        ("Misanthropic Vampire", 15, 6),
        ("Lowlife Vampire", 12, 9),
        ("Common Vampire", 10, 5),
        ("Draci (Old Vampire)", 20, 10) 
    ] 
 
    return random.choice([orcs, vamps]) 

 
# Now for the non-repeating spawn system: 
recent_enemies = [] 
max_history = 2 

 
def encounter(player, menu_font, sprite): 
    sprite = None 
 
    num_enemies = 1 
    #elif player.level <= 5: 
    #    num_enemies = 2 
    #else: 
    #    num_enemies = random.randint(2, 3) 
     
    enemies = [] 
    enemy_pool = enemy_types() 
    for i in range(num_enemies): 
        enemy_pool = enemy_types() 
        enemy = spawn_enemy(enemy_pool) 
        enemies.append(enemy) 
         
    return enemies 

     
def spawn_enemy(enemy_pool): 
    global recent_enemies, sprite 
     
    available = [potato for potato in enemy_pool if potato not in recent_enemies] 
     
    if not available: 
        recent_enemies = [] 
        available = enemy_pool 
         
    enemy_data = random.choice(available) 
    name, hp, attack = enemy_data 
    enemy = Enemy(name, hp, attack, cal(hp, attack), None)  
             
    recent_enemies.append((name, hp, attack)) 
    if len(recent_enemies) > max_history: 
        recent_enemies.pop(0)     
    return enemy 

     
def dungeons(): 
    rooms = { 
        "Cellar": [ 
            ["The cellar is brisk and reeks of cadavers,",
            "rats feasting on decomposing carcasses,",
             "much like Kayzuru..."],
            ["The cool air, infused fresh smell of debris,",
            "attacks your nostrils as you cough through the dust"],
            ["The decay of stone and convicts causes you to quiver",
            "as you hear rats rushing through the walls."] 
        ],
        "Executioner Room": [ 
            ["The grotesque stench lingers in the execution room,",
             "blood lapped up by nutria and muskrats."],
            ["Ceremonious torches at each corner sit",
             "ominously as the smell of death fills the air"],
            ["The bleakness of the executioner's room",
             "is similar to that of your time in Seerjul..."] 
        ],
        "Transition": [ 
            ["Ash-filled smoke fills your lungs as you lug through the",
            "debris of the once anguished prison turns to rubble."],
            ["Your legs feel shaky under the weight of the",
             "distressed spirits in this room.",
             "The gods are watching..."],
            ["The various moist and burnt books",
             "fill you with a sense of melancholy."] 
        ],
        "Broken Wall": [ 
            ["The large hole in the wall would",
             "be convenient if it weren't so high up."],
            ["The wasteland that is the once feared",
             "Empire is almost poetic in its justice."],
            ["The various limbs and humans-turned-statues from the",
             "fire is ingrained in your memory.",
             "it pulls you back to Kayzuru..."] 
        ] 
    } 
    return rooms 

 
recent_rooms = [] 
max_history_room = 1 

 
def room(recent_rooms, font_menu, room_images): 
    victory_font = pygame.font.Font(None, 35) 
     
    rooms = dungeons() 
    room_names = list(rooms.keys()) 
     
    available = [carrot for carrot in room_names if carrot not in recent_rooms] 
     
    if not available: 
        recent_rooms.clear() 
        available = room_names 
     
    current_room = random.choice(available) 
    screen.fill(BLACK) 
    start_time = pygame.time.get_ticks() 
    while pygame.time.get_ticks() - start_time < 1500: 
       pygame.time.wait(10) 
    aside = random.choice(rooms[current_room]) 
    uhh_variable = font.render(f"--- {current_room} ---", True, WHITE) 
    uhh_variable_rect = uhh_variable.get_rect(center=(350, 50)) 
    screen.blit(uhh_variable, uhh_variable_rect) 
    y_offset = 100 
    for line in aside: 
        room_text = font.render(line, True, WHITE) 
        room_text_rect = room_text.get_rect(center=(350, y_offset)) 
        screen.blit(room_text, room_text_rect) 
        y_offset += 35  
    pygame.display.update() 
    start_time = pygame.time.get_ticks() 
    while pygame.time.get_ticks() - start_time < 3000: 
        pygame.time.wait(10) 
    screen.fill(BLACK) 
    pygame.display.update() 
    recent_rooms.append(current_room) 
    if len(recent_rooms) > max_history_room: 
        recent_rooms.pop(0)     
     
    return current_room, room_images[current_room] 

 
def combat_loop(player, enemies, screen, menu_surface, current_background, WHITE, BLACK): 
    global  waiting 
    global choosing 
    global game_state 
 
    waiting = False 
     
    combat_log = UIPanel(x=5, y=575, width=538, height=120, title="combat_log")
    
    for i, enemy in enumerate(enemies): 
        # ONLY spawn once here, then fight
        screen.blit(current_background, (0, 0))
        attack_menu(screen, player, player.floor, current_background, menu_surface, WHITE)
        spawn(enemy)  # Draw enemy once
        
        # Show encounter info
        encounter_text = f"Encounter: {enemy.name} - HP: {enemy.hp}, ATK: {enemy.attack}"
        enemy_hp_percent = enemy.hp / enemy.max_hp
        bar_width = int(300 * enemy_hp_percent)
        pygame.draw.rect(screen, (200, 0, 0), (10, 555, bar_width, 15))
        pygame.draw.rect(screen, WHITE, (10, 555, 300, 15), 2)
        screen.blit(font_menu.render(encounter_text, True, WHITE), (10, 540))
        pygame.display.update()
        
        time_()
     
    for enemy in enemies: 
        while enemy.hp > 0 and player.hp > 0: 
            player_attack(player, enemy, screen, current_background, WHITE, BLACK)
        
            enemy_hp_percent = enemy.hp / enemy.max_hp
            bar_width = int(300 * enemy_hp_percent)
            pygame.draw.rect(screen, (200, 0, 0), (10, 555, bar_width, 15))
            pygame.draw.rect(screen, WHITE, (10, 555, 300, 15), 2)
            pygame.display.flip()
            
            if enemy.hp <= 0: 
                if "orc" in enemy.name.lower(): 
                    try: 
                        orc_death.play() 
                    except Exception as e: 
                        print(f"Error loading orc audio: {e}") 
 
                elif "vampire" in enemy.name.lower(): 
                    try: 
                        vamp_death.play() 
                    except Exception as e: 
                        print(f"Error loading vampire audio: {e}") 
 
                screen.fill(BLACK)
                waiting = True
                pygame.display.update()
                 
                victory_font = pygame.font.Font(None, 35)  # Define font here 
                victory_text = victory_font.render("You survived for now...", True, WHITE) 
                victory_text1 = victory_font.render("[Press SPACE to continue.]", True, WHITE) 
                victory_rect = victory_text.get_rect(center=(350, 50)) 
                victory1_rect = victory_text1.get_rect(center=(350, 550)) 
                screen.blit(victory_text, victory_rect) 
                screen.blit(victory_text1, victory1_rect) 
                pygame.display.update() 
 
                # Award XP to player 
 
                room_reward = enemy.xp_reward 
                player.gain_xp(room_reward, font_menu) 
                 
                level_up = victory_font.render(f"Gained {room_reward} Experience", True, WHITE) 
                l2 = victory_font.render(f"{player.xp}/{player.xp_to_next_level}", True, WHITE) 
                level_up_rect = level_up.get_rect(center=(350, 490)) 
                screen.blit(level_up, level_up_rect) 
                l2_rect = l2.get_rect(center=(350, 520)) 
                screen.blit(l2, l2_rect) 
                pygame.display.update() 
                clock.tick(60)
 
                while player.xp >= player.xp_to_next_level: 
                    player.level_up() 
 
                while waiting: 
                    for event in pygame.event.get(): 
                        if event.type == pygame.QUIT: 
                            pygame.quit() 
                            sys.exit() 
                        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE: 
                            waiting = False

                    clock.tick(60) 
                return 
                 
            roll = random.random() 
             
            if roll < 0.30: 
                combat_log.add_text(font_menu, f"{enemy.name} has been weakened by your god!", WHITE, 100) 
              
                combat_log.add_text(font_menu, f"{enemy.name} misses their attack!", WHITE, 80) 
                combat_log.draw(screen, font_menu) 
                pygame.display.update() 
                time_()
                combat_log.clear() 
                pygame.display.update() 
                pass 
            else:  # Enemy hits 
                attack1 = enemy.attack 
                player.hp -= attack1 
                player.hp = max(player.hp, 0) 
                combat_log.add_text(font_menu, f"You stand no chance against this foe.", WHITE, 100) 
                     
                combat_log.add_text(font_menu, f"{enemy.name} dealt {attack1} to you!", WHITE, 80) 
                combat_log.draw(screen, font_menu) 
                pygame.display.update() 
                time_() 
                combat_log.clear() 
                pygame.display.update() 
                pass 
             
        if player.hp <= 0: 
            screen.fill(BLACK) 
            death_text = font.render("You Have Died...", True, WHITE) 
            death_rect = death_text.get_rect(center=(350, 350)) 
            screen.blit(death_text, death_rect) 
            pygame.time.wait(1000) 
            final_text = font.render("This is the end of you.", True, WHITE) 
            final_rect = final_text.get_rect(center=(350, 250)) 
            screen.blit(final_text, final_rect) 
            pygame.display.update()  
            
            waiting = True 
            while waiting: 
                for event in pygame.event.get(): 
                    if event.type == pygame.QUIT: 
                        pygame.quit() 
                        sys.exit() 
                    elif event.type == pygame.KEYDOWN: 
                        waiting = False 
                        time_()
                        exit(0)

            clock.tick(60) 
            return
        
def fade_in(surface, screen, duration=2000):
    for alpha in range(0, 256, 7):
        screen.fill(BLACK)
        surface.set_alpha(alpha)
        screen.blit(surface, (0, 0))
        pygame.display.update()
        clock.tick(60)
             
#################################################################################################

try:
    icon = pygame.image.load("Backgrounds And Assets/Desolate-Icon.png")
    pygame.display.set_icon(icon)
except Exception:
    print("Icon not found.")
    
screen = pygame.display.set_mode((700, 700)) 
pygame.display.set_caption("DESOLATE") 

try: 
    background = pygame.image.load("Backgrounds And Assets/Title Screen.png") 
except pygame.error: 
    print("Error: The background image 'Title Screen.png' was not found.") 
    background = pygame.Surface((700, 700))  # Create a blank surface if image not found 
 
try: 
    intro = pygame.image.load("Backgrounds And Assets/Intro 1.jpg") 
except pygame.error: 
    background = pygame.Surface((700, 700)) 
                             
try: 
    cellar = pygame.image.load("Backgrounds And Assets/Cellar.jpg") 
except pygame.error: 
    print("Error: The background image 'Cellar' was not found.") 
    background = pygame.Surface((700, 700)) 
 
try: 
    executioner_room = pygame.image.load("Backgrounds And Assets/Executioner Room.jpg") 
except pygame.error: 
    print("Error: The background image 'Executioner Room' was not found.") 
    background = pygame.Surface((700, 700)) 
     
try: 
    transition = pygame.image.load("Backgrounds And Assets/Transition.png") 
except pygame.error: 
    print("Error: The background image 'Transition' was not found.") 
    background = pygame.Surface((700, 700)) 
     
try: 
    broken_wall = pygame.image.load("Backgrounds And Assets/Broken Wall.png") 
except pygame.error: 
    print("Error: The background image 'Broken Wall' was not found.") 
    background = pygame.Surface((700, 700)) 
    
try: 
    cart = pygame.image.load("Backgrounds And Assets/Prisoner Cart.png") 
except pygame.error: 
    print("Error: The background image 'Broken Wall' was not found.") 
    background = pygame.Surface((700, 700))
    
try: 
    dray = pygame.image.load("Backgrounds And Assets/Prisoner Dray.png") 
except pygame.error: 
    print("Error: The background image 'Broken Wall' was not found.") 
    background = pygame.Surface((700, 700)) 
     
room_images = { 
    "Cellar": cellar,
    "Executioner Room": executioner_room,
    "Transition": transition,
    "Broken Wall": broken_wall,
    "Cart": cart,
    "Dray": dray
}

current_background = background 
 
font = pygame.font.Font(None, 35) 
 
global sprite 
 
running = True 
game_state = "title" 
music_started = False
while running: 
    # TITLE SCREEN STATE 
    if game_state == "title": 
        
        if not music_started:
            pygame.mixer.music.set_volume(1)
            pygame.mixer.music.load("Audio/Music/Exaltation of Inanna Main Menu OST.mp3") 
            pygame.mixer.music.play(-1)
            music_started = True

        screen.fill(BLACK) 
        screen.blit(background, (0, 0)) 
         
        text = font.render("Desolation Awaits...", True, WHITE) 
        outline = font.render("Desolation Awaits...", True, BLACK) 
        text1 = font.render("[Press Space To Start]", True, WHITE) 
        outline1 = font.render("[Press Space To Start", True, BLACK) 
        text_rect = text.get_rect(center=(350, 50)) 
        text1_rect = text1.get_rect(center=(350, 550)) 
     
        screen.blit(outline, (text_rect.x - 2, text_rect.y - 2)) 
        screen.blit(outline, (text_rect.x + 2, text_rect.y - 2)) 
        screen.blit(outline, (text_rect.x - 2, text_rect.y + 2)) 
        screen.blit(outline, (text_rect.x + 2, text_rect.y + 2)) 
        screen.blit(text, text_rect) 
 
        screen.blit(outline1, (text1_rect.x - 2, text1_rect.y - 2)) 
        screen.blit(outline1, (text1_rect.x + 2, text1_rect.y - 2)) 
        screen.blit(outline1, (text1_rect.x - 2, text1_rect.y + 2)) 
        screen.blit(outline1, (text1_rect.x + 2, text1_rect.y + 2)) 
        screen.blit(text1, text1_rect) 
        pygame.display.update() 
 
        for event in pygame.event.get(): 
            if event.type == pygame.QUIT: 
                running = False 
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE: 
                music_started = False
                game_state = "prison"
                
    elif game_state == "prison":
        screen.fill(BLACK)
        philosophy_lecture = [ 
            "Is man truly free to choose as he pleases?",
            "Or are we bound?",
            "Bound by a higher power?",
            "Bound by fate?",
            "Bound by our innate moral compass?",
            "Some philosophies persevere,",
            "while others fade out and die.",
            "In whichever way you look at it, nothing changes.",
            "Conversely, nothing persists.",
            "In this world, only one belief certain:",
            "Question everything",
        ] 
         
        y_pos = 20 
        screen.fill(BLACK)
        pygame.display.update() 
        
        for i in philosophy_lecture: 
            line = font.render(i, True, WHITE)  
            line_rect = line.get_rect(center=(350, y_pos)) 
            screen.blit(line, line_rect)
            pygame.display.update()
            time_()
            y_pos += 30
        
        time_()
        time_()
        
        fade_in(cart, screen)
        pygame.display.flip()
        time_()
        time_()
        time_()
        
        philosophy_lecture_2 = ["It has been over a decade since you left your birthplace.",
                                "Seerjul, capital of the planet Seeriul, a 'utopia'",
                                "After your pilgrimage",
                                "and weeks of attempts of converting citizens",
                                "the imperial guards have arrested you for blasphemy.",
                                "But how blasphemous are you really?"
                                ]
        
        era = font.render('"This is the closing week of the 7th era"', True, WHITE)
        era2 = font.render('"And the final hours of my life."', True, WHITE)
        
        era_rect = era.get_rect(center = (350, 20))
        era2_rect = era2.get_rect(center = (350, 40))
        
        screen.blit(era, era_rect)
        time_()
        pygame.display.flip()
        screen.blit(era2, era2_rect)
        time_()
        pygame.display.flip()
        time_()
        y_pos = 130
        for i in philosophy_lecture_2: 
            line = font.render(i, True, WHITE)  
            line_rect = line.get_rect(center=(350, y_pos)) 
            screen.blit(line, line_rect)
            pygame.display.update()
            time_()
            y_pos += 30
    
        for volume in range(100, -1, -2):
            pygame.mixer.music.set_volume(volume / 100)
            pygame.time.wait(25)
            music_started = False
            
        if not music_started:
            pygame.mixer.music.set_volume(1)
            pygame.mixer.music.load("Audio/Music/PrisonIntroMusic.wav") 
            pygame.mixer.music.play(-1)
            music_started = True
            
        for volume in range(0, 101, 2):
            pygame.mixer.music.set_volume(volume/100)
            pygame.time.wait(10)
            
        fade_in(dray, screen)
            
        tower = font.render("The tower looms ominously in the distance...", True, WHITE)
        tower_rect = tower.get_rect(center = (350, 20))
        screen.blit(tower, tower_rect)
        pygame.display.flip()
        time_()
        time_()
        time_() 
        game_state = "creation"          
     
    # CREATION STATE 
    elif game_state == "creation": 

        player_name = "" 
        input_active = True 
        player_faction = None 
        factions_dict = factions() 
        input_factions = True 
 
        screen.fill(BLACK) 
        char_creation = pygame.image.load("Backgrounds And Assets/Character Creation.png") 
        fade_in(char_creation, screen)
        
        while input_active: 
            input_box = pygame.Rect(200, 600, 300, 30) 
            screen.fill(BLACK) 
            screen.blit(char_creation, (0, 0)) 
            creation_text = font.render('"What Is Your Name, Heretic?"', True, WHITE) 
            creation_text_rect = creation_text.get_rect(center=(350, 630)) 
            screen.fill(BLACK, input_box) 
            name_text = font.render(player_name, True, WHITE) 
            for event in pygame.event.get(): 
                if event.type == pygame.QUIT: 
                    pygame.quit() 
                    sys.exit() 
                if event.type == pygame.KEYDOWN: 
                    if event.key == pygame.K_RETURN:  # Enter key 
                        input_active = False 
                        max_length = 16 
                        if len (player_name) > max_length: 
                            player_name = player_name[:max_length] 
                            player_name = player_name.strip() 
                    elif event.key == pygame.K_BACKSPACE: 
                        player_name = player_name[:-1] 
                    else: 
                        player_name += event.unicode 
             
            screen.blit(creation_text, (160, 580)) 
            screen.blit(name_text, (205, 605)) 
            pygame.display.update() 
            clock.tick(60)

        faction_confirmed = False
        
        while not faction_confirmed and running:
         
            choosing_faction = True
            while choosing_faction and running:
            
                screen.fill(BLACK) 
                screen.blit(char_creation, (0, 0)) 
                faction_text = font.render("Choose Your Faction: 1. Lagash  2. Akkad  3. Ishin", True, WHITE) 
                faction_text1 = font.render(f'"And where do you hail from, {player_name}?"', True, WHITE) 
                faction_text_rect = faction_text.get_rect(center=(350, 610)) 
                faction_text_rect1 = faction_text1.get_rect(center=(350, 580))   
                screen.blit(faction_text, faction_text_rect) 
                screen.blit(faction_text1, faction_text_rect1) 
                pygame.display.update() 
             
                for event in pygame.event.get(): 
                    if event.type == pygame.KEYDOWN and event.key == pygame.QUIT: 
                        running = False 
                        choosing_faction = False
                    elif event.type == pygame.KEYDOWN and event.key == pygame.K_1:
                        player_faction = "Lagash" 
                        choosing_faction = False 
                    elif event.type == pygame.KEYDOWN and event.key == pygame.K_2: 
                        player_faction = "Akkad" 
                        choosing_faction = False 
                    elif event.type == pygame.KEYDOWN and event.key == pygame.K_3: 
                        player_faction = "Ishin"
                        choosing_faction = False 
            clock.tick(60)
 
            if running and player_faction:

                confirming = True 
                faction_lore_dict = faction_lore() 
                lore_lines = faction_lore_dict[player_faction] 
                faction_info = factions_dict[player_faction] 
             
                while confirming and running: 
                    screen.fill(BLACK) 
                    screen.blit(char_creation, (0, 0)) 
     
                    text_lines = [ 
                        f"Faction Selected: {player_faction}"
                        ""
                     ] 
 
                    text_lines.extend(lore_lines) 
                    text_lines.extend([ 
                        "",
                        f"Health: {faction_info.health}",
                        f"Crit Boost: {faction_info.crit_boost}",
                        f"Crit Rate: {faction_info.crit_rate}",
                        f"Attack: {faction_info.attack}",
                        "",
                        "Press 1 to confirm and begin or 2 for re-selection." 
                ]) 
                 
                    y_pos = 100 
                    for line in text_lines: 
                        text = font.render(line, True, WHITE) 
                        screen.blit(text, (50, y_pos)) 
                        y_pos += 40 
                 
                    pygame.display.update() 
                 
                    for event in pygame.event.get(): 
                        if event.type == pygame.QUIT: 
                            pygame.quit() 
                            sys.exit() 
                        elif event.type == pygame.KEYDOWN and event.key == pygame.K_2: 
                            confirming = False 
                            go_back = True  
                        elif event.type == pygame.KEYDOWN and event.key == pygame.K_1: 
                            confirming = False
                            faction_confirmed = True
                    clock.tick(60) 
            if faction_confirmed:
                age = random.randint(21,25)
                screen.fill(BLACK)
                age_ = font.render("Rolling For Age...", True, WHITE)
                age_rect = age_.get_rect(center = (350,350))
                screen.blit(age_, age_rect)
                pygame.display.update()
                time_()
                player = Player(player_name, factions_dict[player_faction], age) 
                if running: 
                    game_state = "intro" 
 
    # INTRO STATE 
    elif game_state == "intro": 
        lines = [ 
            "Londinium Tower, 19th Day of Liur, 7E 274",
            "You stand at the hundredth of the Tower,",
            "watching the infamous bridge burn to the ground.",
            "You run and grab an old sword.",
            "Your eyes shine bright before the great fire,",
            "with macabre satisfaction",
            "the corruption of the Empire burning before your eyes.",
            "Their false gods have forsaken them,",
            "leaving them in a land of distress.",
        ] 
         
        y_pos = 20 
        screen.fill(BLACK) 
        screen.blit(intro, (0, 0)) 
        pygame.display.update() 
         
        for line in lines: 
            pretext = font.render(line, True, WHITE) 
            outline3 = font.render(line, True, BLACK) 
            pretext_rect = pretext.get_rect(center=(350, y_pos)) 
            screen.blit(outline3, (pretext_rect.x - 2, pretext_rect.y - 2)) 
            screen.blit(outline3, (pretext_rect.x + 2, pretext_rect.y - 2)) 
            screen.blit(outline3, (pretext_rect.x - 2, pretext_rect.y + 2)) 
            screen.blit(outline3, (pretext_rect.x + 2, pretext_rect.y + 2)) 
            screen.blit(pretext, pretext_rect) 
            pygame.display.update() 
             
            start_time = pygame.time.get_ticks() 
            while pygame.time.get_ticks() - start_time < 500: 
                clock.tick(60) 
            y_pos += 30 
         
        start_text = font.render("Press Space To Continue", True, WHITE) 
        outline4 = font.render("Press Space To Continue", True, BLACK) 
        start_text_rect = start_text.get_rect(center=(350, 650)) 
        screen.blit(outline4, (start_text_rect.x - 2, start_text_rect.y - 2)) 
        screen.blit(outline4, (start_text_rect.x + 2, start_text_rect.y - 2)) 
        screen.blit(outline4, (start_text_rect.x - 2, start_text_rect.y + 2)) 
        screen.blit(outline4, (start_text_rect.x + 2, start_text_rect.y + 2)) 
        screen.blit(start_text, start_text_rect) 
        pygame.display.update() 
         
        waiting = True 
        while waiting and running: 
            for event in pygame.event.get(): 
                if event.type == pygame.QUIT: 
                    running = False 
                    waiting = False 
                elif event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                    music_started = False
                    waiting = False 
            clock.tick(60) 
         
        if running: 
            game_state = "combat" 
     
    # COMBAT STATE 
    elif game_state == "combat":
        current_floor = player.floor
        while current_floor > 0:
            if not music_started:
                pygame.mixer.music.load("Audio/Music/Dungeon OST.wav")
                pygame.mixer.music.play(-1)
                music_started = True
            screen.fill(BLACK) 
            current_room, current_background = room(recent_rooms, font_menu, room_images) 
            screen.blit(current_background, (0, 0)) 
            pygame.display.update() 
            current_floor = player.progression() 
            attack_menu(screen, player, current_floor, current_background, menu_surface, WHITE) 
            pygame.display.flip() 
            enemies = encounter(player, font_menu, None) 
            combat_loop(player, enemies, screen, menu_surface, current_background, WHITE, BLACK) 
            clock.tick(60)

            if player.floor == 0:
                screen.fill(BLACK)
                w = font.render("YOU WIN!!!", True, WHITE)
                w_rect = w.get_rect(center=(350, 350))
                screen.blit(w, w_rect)
                pygame.display.update()
                waiting = True 
                while waiting and running: 
                    for event in pygame.event.get():
                        if event.type == pygame.QUIT: 
                            running = False 
                            waiting = False

            else:
                # After combat, loop for next room 
                game_state = "combat" 
 
pygame.quit() 
sys.exit()
