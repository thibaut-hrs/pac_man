import pygame


class Design:
	def __init__(self) -> None:
		self.font = pygame.font.SysFont("Arial", 24)
		self.text_color = (255, 255, 255)

		self.bg_image = pygame.image.load("assets/background.jpg")


class ScreenLayout():
	def __init__(self, maze: list[list[int]], screen_width: int = 2100, screen_height: int = 1500, padding: int = 150) -> None:
			self.screen_width = screen_width
			self.screen_height = screen_height
			self.padding = padding

			self.row_len = len(maze)
			self.col_len = len(maze[0])

			available_width = self.screen_width - (self.padding * 2)
			available_height = self.screen_height - (self.padding * 2)

			self.cell_size = min(available_width / self.col_len, available_height / self.row_len)
			self.line_size = 4 if self.row_len < 10 else (3 if self.row_len < 20 else 2)

			self.offset_x = (self.screen_width - self.cell_size * self.col_len) / 2
			self.offset_y = (self.screen_height - self.cell_size * self.row_len) / 2