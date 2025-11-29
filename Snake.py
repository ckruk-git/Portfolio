import pygame
import time
import random

pygame.init()

biały = (255,255,255)
czarny = (0,0,0)
zielony = (0,255,0)
niebieski = (0,0,255)
czerwony = (255,0,0)

szerokosc, wysokosc = 1000, 800

game_display = pygame.display.set_mode((szerokosc, wysokosc))
pygame.display.set_caption("Gra węża")

zegar = pygame.time.Clock()

szer_weza = 10
dlug_weza = 10
szybkosc_weza = 10

wiadomosc_czcionka = pygame.font.SysFont('ubuntu', 25)
wynik_czcionka = pygame.font.SysFont('ubuntu', 25)

def drukuj_wynik(wynik):
    tekst = wynik_czcionka.render("Wynik: " + str(wynik), True, niebieski)
    game_display.blit(tekst, [0,0])

def narysuj_weza(rozmiar_weza, pixele_weza):
    for pixel in pixele_weza:
        pygame.draw.rect(game_display, zielony, [pixel[0], pixel[1],szer_weza, dlug_weza])

def odpal_gre():

    koniec_gry = False
    zamknij_gre = False

    x = szerokosc / 2
    y = wysokosc / 2

    x_predkosc = 0
    y_predkosc = 0

    pixele_weza = [[x,y]]
    snake_length = 1

    cel_x = round(random.randrange(0, szerokosc-dlug_weza) / 10.0) * 10.0
    cel_y = round(random.randrange(0, wysokosc-szer_weza) / 10.0) * 10.0

    while not koniec_gry:

        while zamknij_gre:
            game_display.fill(czarny)
            koniec_gry_wiadomosc = wiadomosc_czcionka.render("Koniec gry", True, czerwony)
            game_display.blit(koniec_gry_wiadomosc, [szerokosc / 2, wysokosc / 2])
            drukuj_wynik(snake_length - 1)
            pygame.display.update()

            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        koniec_gry = True
                        zamknij_gre = False
                    if event.key == pygame.K_ENTER:
                        odpal_gre()
                if event.type == pygame.QUIT:
                    koniec_gry = True
                    zamknij_gre = False

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                koniec_gry = True
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    x_predkosc = 0
                    y_predkosc = -szer_weza
                if event.key == pygame.K_DOWN:
                    x_predkosc = 0
                    y_predkosc = szer_weza
                if event.key == pygame.K_LEFT:
                    x_predkosc = -dlug_weza
                    y_predkosc = 0
                if event.key == pygame.K_RIGHT:
                    x_predkosc = dlug_weza
                    y_predkosc = 0

        if x<0 or x >= szerokosc or y<0 or y >= wysokosc:
            koniec_gry = True

        x += x_predkosc
        y += y_predkosc

        game_display.fill(biały)
        pygame.draw.rect(game_display, niebieski,[cel_x, cel_y, szer_weza, dlug_weza])

        pixele_weza.append([x,y])

        if len(pixele_weza) > snake_length:
            del pixele_weza[0]

        for pixel in pixele_weza[:-1]:
            if pixel == [x,y]:
                koniec_gry = True

        narysuj_weza(szer_weza, pixele_weza)
        drukuj_wynik(snake_length - 1)

        pygame.display.update()

        if x == cel_x and y == cel_y:
            cel_x = round(random.randrange(0, szerokosc-dlug_weza) / 10.0) * 10.0
            cel_y = round(random.randrange(0, wysokosc-szer_weza) / 10.0) * 10.0
            snake_length += 1

        zegar.tick(szybkosc_weza)

    pygame.quit()
    quit()

odpal_gre()