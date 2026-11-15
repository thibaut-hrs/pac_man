from game.ghosts import RedGhost, YellowGhost, GreenGhost, BlueGhost
from visualization.visual_data import Design, ScreenLayout
from utils.get_player_start import get_player_start
from visualization.draw import draw_maze, draw_score
from get_data.parsing_config import BasicData
from game.pacgums import PacgumManager
from game.score import ScoreManager
from game.player import Player
import pygame


def main_visual(maze: list[list[int]], data: BasicData):
	pygame.init()
	layout = ScreenLayout(maze)
	design = Design()

	player_start = get_player_start(maze)
	player = Player(player_start)
	pacgums = PacgumManager(maze, player_start, ratio=0.7)
	score_manager = ScoreManager(
		data.points_per_pacgum,
		data.points_per_super_pacgum,
		data.points_per_ghost
	)
	red_ghost = RedGhost(maze)
	blue_ghost = BlueGhost(maze)
	green_ghost = GreenGhost(maze)
	yellow_ghost = YellowGhost(maze)
	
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

			previous_position = (player.row, player.col)

			player.handle_input(event)

			current_position = (player.row, player.col)

		if current_position != previous_position:
			collected = pacgums.collect(current_position)

			if collected is not None:
				score_manager.collect_pacgum(collected)

		delta_time = clock.tick(60) / 1000
		player.update(maze, delta_time)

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
			player.row
		)

		blue_ghost.draw(
			screen,
			layout,
			player.col,
			player.row
		)

		green_ghost.draw(
			screen,
			layout,
			player.col,
			player.row
		)

		yellow_ghost.draw(
			screen,
			layout,
			player.col,
			player.row
		)

		pygame.display.flip()
		clock.tick(60)
	pygame.quit()