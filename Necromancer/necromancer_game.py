import pygame, sys, random, math, os
from random import randint, choice
 
class Player(pygame.sprite.Sprite):
   
    ####Inirialize the player class and load the player graphics, set the player's position and gravity
    def __init__(self):
        super().__init__()
        player_walk_1 = pygame.image.load("Player_Graphics/player_idle.png").convert_alpha()
        player_walk_2 = pygame.image.load("Player_Graphics/player_walk.png").convert_alpha()
        self.player_walk = [player_walk_1, player_walk_2]
        self.player_jump = pygame.image.load("Player_Graphics/player_jump.png").convert_alpha()
        self.player_attack_1 = pygame.image.load("Player_Graphics/player_attack.png").convert_alpha()
        self.player_attack_2 = pygame.image.load("Player_Graphics/player_attack_1.png").convert_alpha()
        self.player_attack_3 = pygame.image.load("Player_Graphics/player_attack_2.png").convert_alpha()
        self.player_attack_4 = pygame.image.load("Player_Graphics/player_attack_1.png").convert_alpha()
        self.player_attack_5 = pygame.image.load("Player_Graphics/player_attack.png").convert_alpha()
        self.player_attack = [self.player_attack_1, self.player_attack_2, self.player_attack_3, self.player_attack_4, self.player_attack_5]
        self.fireball_1 = pygame.image.load("Player_Graphics/Fireball1.png").convert_alpha()
        self.fireball_2 = pygame.image.load("Player_Graphics/Fireball2.png").convert_alpha()
        self.fireball = [self.fireball_1, self.fireball_2]
        self.player_index = 0
        self.image = self.player_walk[self.player_index]    
        self.image = pygame.transform.rotozoom(self.image, 0, 3)
        self.rect = self.image.get_rect(midbottom=(100, 500))
        self.jump_sound = pygame.mixer.Sound('audio/Jump_00.mp3')
        self.jump_sound.set_volume(1)
        self.attack_sound = pygame.mixer.Sound('audio/fireball.mp3')
        self.attack_sound.set_volume(.25)
        self.last_shot = pygame.time.get_ticks()
        self.cooldown = 500
        self.attack = False
        self.f_pressed = False
        self.gravity = 0
    #### if user hits space and the player is on the ground, apply a negative gravity to make the player jump
    def player_input(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_SPACE] and self.rect.bottom >= 500:
            self.gravity = -20
            self.jump_sound.play()

        ### if player hits f fireball sound and set attack state to true (only once per press)
        if keys[pygame.K_f] and not self.f_pressed:
            self.attack_sound.play()
            self.attack = True
            self.f_pressed = True
        elif not keys[pygame.K_f]:
            self.f_pressed = False
            

    #### apply gravity to the player and check if the player is on the ground, if so set the player's position to the ground level 
    def apply_gravity(self):    
        self.gravity += 1
        self.rect.y += self.gravity
        if self.rect.bottom >= 500:
            self.rect.bottom = 500
   
    def animation_state(self):
        #jump
        if self.rect.bottom < 500:
            self.image = self.player_jump
            self.image = pygame.transform.rotozoom(self.image, 0,3)

    ##### cycle through player walking frames to simulate walking animation
        else:
            self.player_index += 0.1
            if self.player_index >= len(self.player_walk):
                self.player_index = 0
            self.image = self.player_walk[int(self.player_index)]
            self.image = pygame.transform.rotozoom(self.image, 0, 3)
        ### if player is attacking cycle through attack animation
        bullet_time = pygame.time.get_ticks()
        ## if attacking and enough time has passed since you last shot shoot again
        if self.attack == True and bullet_time - self.last_shot > self.cooldown:
            self.player_index +=0.1
            # create bullet
            bullet = Bullets(self.rect.right, self.rect.centery)
            bullet_group.add(bullet)
            self.last_shot = bullet_time
            #go through attack animations and return to non attacking state
            if self.player_index >= len(self.player_attack):
                self.player_index = 0
            self.image = self.player_attack[int(self.player_index)]
            self.image = pygame.transform.rotozoom(self.image, 0, 3)
            self.attack = False

    ##### update rthe player by calling the player input, apply gravity and animation state functions
    def update(self):
        self.player_input()
        self.apply_gravity()
        self.animation_state()
    
class Bullets(pygame.sprite.Sprite):
    def __init__(self, x, y):
        pygame.sprite.Sprite.__init__(self)
        self.image = pygame.image.load("Player_Graphics/Fireball1.png").convert_alpha()
        self.image = pygame.transform.rotozoom(self.image, 0, 5)
        self.rect = self.image.get_rect()
        self.rect.left = x
        self.rect.centery = y
        self.zombie_death_sound = pygame.mixer.Sound('audio/zombie_dead.wav')
        self.zombie_death_sound.set_volume(1)
        self.skeleton_death_sound = pygame.mixer.Sound('audio/bones.wav')
        self.skeleton_death_sound.set_volume(1)
        self.bat_death_sound = pygame.mixer.Sound('audio/bat.ogg')
        self.bat_death_sound.set_volume(1)

    #### move bullets and kill if they go too far off screen
    def update(self):
        global score
        self.rect.x +=5
        if self.rect.left > 400:
            self.kill()
        # check which enemy is hit by bullet and play poper death noise and update score
        collided_enemies = pygame.sprite.spritecollide(self, enemy_group, False)
        if collided_enemies:
            for enemy in collided_enemies:
                if enemy.type == 'zombie':
                    self.zombie_death_sound.play()
                    score += 1
                elif enemy.type == 'skeleton':
                    self.skeleton_death_sound.play()
                    score += 1
                elif enemy.type == 'bat':
                    self.bat_death_sound.play()
                    score +=2
                enemy.kill()
            self.kill()
       
class Enemy(pygame.sprite.Sprite):
    ####Inirialize the enemy class and load the enemy graphics, set the enemy's position and gravity
    def __init__(self, type):
        super().__init__()
        self.type = type
        if self.type == 'bat':
            self.vertical_speed = 8
            self.vertical_direction = 1
        #### initialize zombie and animate
        if type == 'zombie':
            
            zombie_walk_1 = pygame.image.load("Enemy_Graphics/zombie_walk.png").convert_alpha()
            zombie_walk_2 = pygame.image.load("Enemy_Graphics/zombie_walk_1.png").convert_alpha()
            zombie_walk_3 = pygame.image.load("Enemy_Graphics/zombie_walk_2.png").convert_alpha()
            self.frames = [zombie_walk_1, zombie_walk_2, zombie_walk_3]
            y_pos = 500
        
        if type == 'bat':

            bat_1 = pygame.image.load("Enemy_Graphics/bat_1.png").convert_alpha()
            bat_2 = pygame.image.load("Enemy_Graphics/bat_2.png").convert_alpha()
            bat_3 = pygame.image.load("Enemy_Graphics/bat_3.png").convert_alpha()
            self.frames = [bat_1, bat_2, bat_3]
            y_pos = 420

        ###initialize skeleton and animate
        if type == 'skeleton':
            skeleton_walk_1 = pygame.image.load("Enemy_Graphics/skeleton_walk.png").convert_alpha()
            skeleton_walk_2 = pygame.image.load("Enemy_Graphics/skeleton_walk_1.png").convert_alpha()
            skeleton_walk_3 = pygame.image.load("Enemy_Graphics/skeleton_walk_2.png").convert_alpha()
            skeleton_walk_4 = pygame.image.load("Enemy_Graphics/skeleton_walk_3.png").convert_alpha()
            skeleton_walk_5 = pygame.image.load("Enemy_Graphics/skeleton_walk_4.png").convert_alpha()
            skeleton_walk_6 = pygame.image.load("Enemy_Graphics/skeleton_walk_5.png").convert_alpha()
            self.frames = [skeleton_walk_1, skeleton_walk_2, skeleton_walk_3, skeleton_walk_4, skeleton_walk_5, skeleton_walk_6]
            y_pos = 500
        # animate skeleton or zombie
        self.animation_index = 0
        self.image = self.frames[self.animation_index]
        self.rect = self.image.get_rect(midbottom=(random.randint(900,1000),y_pos))
           
    #### cycle through enemy walking frames to simulate waling animation
    def animation_state(self):
        self.animation_index += 0.1
        if self.animation_index >= len(self.frames):
            self.animation_index = 0
        self.image = self.frames[int(self.animation_index)]
        if self.type == 'bat':
            scale_factor = 4  # Change this value to adjust bat size (e.g., 1.0 for original, 2.0 for double, etc.)
        else:
            scale_factor = 2  # Keep zombies and skeletons at scale 2
        self.image = pygame.transform.rotozoom(self.image, 0, scale_factor)
        self.rect = self.image.get_rect(midbottom=self.rect.midbottom)
    ##### update the enemy by calling the animation state function
    def update(self):
        self.animation_state()
        self.rect.x -= 8
        if self.type == 'bat':
            self.rect.x -= 5
            self.rect.y += self.vertical_direction * self.vertical_speed
            if self.rect.y > 420 or self.rect.y < 300:
                self.vertical_direction *= -1
        self.destroy()
    ##### if an enemy moves too far off screen it gets destroyed.
    def destroy(self):
        if self.rect.x <= -100:
            self.kill()

def display_score():
    #score###############
    score_surface = score_message_font.render(f'Score: {score}', False, (180,62,255)) 
    score_rect = score_surface.get_rect(topleft = (50, 30))
    screen.blit(score_surface, score_rect)
    ###highscore##############
    highscore_surface = score_message_font.render(f'Highscore: {highscore}', False, (180,62,255))
    highscore_rect = highscore_surface.get_rect(center=(500,30))
    screen.blit(highscore_surface, highscore_rect)

#if player is hit by enemy end the game 
def collision_sprite():
    if pygame.sprite.spritecollide(player.sprite, enemy_group, False):
        enemy_group.empty()
        return False
    
    else:
        return True

# initialize pygame and set up the game window
pygame.init()
pygame.display.set_caption("Necromancer")
screen_width = 1000
screen_height = 500
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("Necromancer")

#declare variables
title_font = pygame.font.Font("font/ByteBounce.ttf", 100)
start_message_font = pygame.font.Font("font/ByteBounce.ttf", 50)
score_message_font = pygame.font.Font("font/ByteBounce.ttf", 70)
clock = pygame.time.Clock()
score = 0
if os.path.exists('highscore.txt'):
    with open('highscore.txt', 'r') as file:
        highscore = int(file.read())
else:
    highscore = 0


start_time = 0
background_music = pygame.mixer.Sound('audio/battleTheme.mp3')
background_music.set_volume(0.10)
background_music.play(loops = -1)
game_active = False


######s Groups
player = pygame.sprite.GroupSingle()
player.add(Player())
enemy_group = pygame.sprite.Group()
bullet_group = pygame.sprite.Group()

#######intro Screen
game_title = title_font.render("Necromancer", True, "#FF0000")
game_title_rect = game_title.get_rect(center=(500, 100))
start_message = start_message_font.render("Press Space To Start", True, "#FF0000")
start_message_rect = start_message.get_rect(center=(500,400))

#####bakcground
bg_surface = pygame.image.load("Background_Graphics/forest_1.png").convert_alpha()
bg_surface = pygame.transform.scale(bg_surface, (screen_width, screen_height))
bg_rect = bg_surface.get_rect(center=(screen_width//2, screen_height//2))
bg_width = bg_surface.get_width()
bg_scroll = 0
tiles = math.ceil(screen_width / bg_width) + 1


####timer
enemy_timer = pygame.USEREVENT + 1
pygame.time.set_timer(enemy_timer, 1500)


while True:

    
    # event handler
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        # if game is active spawn enemies
        if game_active:
            if event.type == enemy_timer:
                enemy_group.add(Enemy(choice(['zombie', 'skeleton', 'bat', 'zombie','bat', 'bat', 'zombie','skeleton','bat','skeleton','bat'])))
        # if game isn't active get a keypress and restart game
        else:
            if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                game_active = True
                start_time = int(pygame.time.get_ticks() / 1000)
                score = 0

    if game_active:
        # draw scrolling background
        
        for i in range(tiles):
            screen.blit(bg_surface, (i * bg_width - bg_scroll, 0))
        bg_scroll += 1
        #reset scroll
        if bg_scroll >= bg_width:
            bg_scroll = 0

        display_score()
        
        player.draw(screen)
        player.update()

        enemy_group.update()
        enemy_group.draw(screen)

        bullet_group.update()
        bullet_group.draw(screen)

        game_active = collision_sprite()

    else:
        ##### game over screen
        screen.blit(bg_surface, bg_rect)
        screen.blit(game_title, game_title_rect)
        screen.blit(start_message, start_message_rect)

        #### if score is 0 this is the first game and your score wint be displayed on the start screen after that the score will be diplayed at the end of each game
        if score == 0:
            screen.blit(start_message, start_message_rect)
        else:
            score_message = score_message_font.render(f'Score: {score}', False, (200,0,0))
            score_message_rect = score_message.get_rect(center = (500, 300))
            screen.blit(score_message, score_message_rect)
            if highscore > 0:
                high_score_message = score_message_font.render(f"HIGHSCORE: {highscore}", False, (200,0,0))
                high_score_message_rect = high_score_message.get_rect(center=(500,200))
                screen.blit(high_score_message, high_score_message_rect)
        if score > 0 and score > highscore:
                highscore_text = str(score)
                with open('highscore.txt', 'w') as file:
                    file.write(str(highscore_text))
                    highscore = score

    pygame.display.update()
    clock.tick(60) # set the frame rate to 60 FPS