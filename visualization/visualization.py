from game.ghosts import RedGhost, OrangeGhost, PinkGhost, BlueGhost
from visualization.draw import draw_maze, draw_score, draw_lives
from visualization.visual_data import Design, ScreenLayout
from utils.get_player_start import get_player_start
from get_data.parsing_config import BasicData
from game.pacgums import PacgumManager
from game.score import ScoreManager
from game.player import Player
import random
import pygame


def main_visual(maze: list[list[int]], data: BasicData):
	pygame.init()
	layout = ScreenLayout(maze)
	design = Design()

	player_start = get_player_start(maze)
	player = Player(player_start, 3)
	pacgums = PacgumManager(maze, player_start, ratio=0.7)
	score_manager = ScoreManager(
		data.points_per_pacgum,
		data.points_per_super_pacgum,
		data.points_per_ghost
	)
	red_ghost = RedGhost(maze)
	blue_ghost = BlueGhost(maze)
	pink_ghost = PinkGhost(maze)
	orange_ghost = OrangeGhost(maze)
	ghosts = [red_ghost, blue_ghost, pink_ghost, orange_ghost]
	
	clock = pygame.time.Clock()
	screen = pygame.display.set_mode((layout.screen_width, layout.screen_height))
	pygame.display.set_caption("Pac-man")
	running = True
	while running:
		mouse_pos = pygame.mouse.get_pos()

		for event in pygame.event.get():
			if event.type == pygame.QUIT:
				running = False
				break

			player.handle_input(event)

		delta_time = clock.tick(60) / 1000
		player.update(maze, delta_time)

		# Check pacgum collection
		current_position = player.get_current_cell()

		collected = pacgums.collect(current_position)

		if collected is not None:
			score_manager.collect_pacgum(collected)

		for ghost in ghosts:
			if ghost.row == current_position[0] and ghost.col == current_position[1]:
				player.lives -= 1
				red_ghost = RedGhost(maze)
				blue_ghost = BlueGhost(maze)
				pink_ghost = PinkGhost(maze)
				orange_ghost = OrangeGhost(maze)
				player_start = get_player_start(maze)
				player = Player(player_start, player.lives)
				ghosts = [red_ghost, blue_ghost, pink_ghost, orange_ghost]

		bg_image = pygame.transform.scale(
										design.bg_image,
										(layout.screen_width,
										layout.screen_height)
										)
		screen.blit(bg_image, (0, 0))

		draw_maze(
			screen,
			layout,
			maze
		)

		pacgums.draw(
			screen,
			layout.cell_size,
			layout.offset_x,
			layout.offset_y,
		)

		player.draw(
			screen,
			layout.cell_size,
			layout.offset_x,
			layout.offset_y,
		)

		draw_score(
			screen,
			design.font,
			score_manager.score,
		)

		red_ghost.draw(
			screen,
			layout,
			player.col,
			player.row,
			delta_time
		)

		blue_ghost.draw(
			screen,
			layout,
			player.col + (player.col - red_ghost.col),
			player.row + (player.row - red_ghost.row),
			delta_time
		)

		dx, dy = 0, 0
		if player.direction == "UP":
			dy = -4
		elif player.direction == "DOWN":
			dy = 4
		elif player.direction == "LEFT":
			dx = -4
		elif player.direction == "RIGHT":
			dx = 4

		pink_ghost.draw(
			screen,
			layout,
			player.col + dx,
			player.row + dy,
			delta_time
		)

		distance = ((orange_ghost.col - player.col) ** 2 + (orange_ghost.row - player.row) ** 2) ** 0.5
		orange_ghost.draw(
			screen,
			layout,
			player.col if distance > 4 else random.choice((0, layout.col_len)),
			player.row if distance > 4 else random.choice((0, layout.row_len)),
			delta_time
		)

		draw_lives(
			screen,
			layout,
			player.lives
		)
		
		if player.lives <= 0: # To change
			running = False
			print("You lost")
		
		pygame.display.flip()
	pygame.quit()