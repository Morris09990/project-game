import pygame
import sys
import random

pygame.init()
WIDTH,HEIGHT = 800,600
screen = pygame.display_set_mode((WIDTH,HEIGHT))
pygame.display.set_caption("Space shooter")

#background
background =pygame.image.load("space.jfif")
background = pygame.transform.scale(background,(WIDTH,HEIGHT))

# player
player = pygame.image.load("player.png")
player = pygame.transform.scale(player,(80, 90))

#enemy
enemy = pygame.image.load("monster.png")
enemy = pygame.transform.scale(enemy,(80, 90))

#bullet
bullet = pygame.image.load("bullet.png")
bullet = pygame.transform.scale(bullet,(10, 50))
bullet_speed = 10

score = 0
font = pygame.font.Sysfont("Arial",30)

clock = pygame.time.clock()