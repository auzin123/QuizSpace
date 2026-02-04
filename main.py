"""Главный модуль."""

import arcade
import config

class GameView(arcade.View):
    """Представление игры."""

    def __init__(self) -> None:
        """Инициализация представления игры."""
        super().__init__()
        self.sprites = arcade.SpriteList()
        self.button = arcade.SpriteSolidColor(200, 100, arcade.color.BLUE)


    def on_key_press(self, symbol: int, _: int) -> None:
        """Обработка нажатия клавиш."""
        if symbol == arcade.key.ESCAPE:
            arcade.exit()


if __name__ == "__main__":
    window = arcade.Window(fullscreen=True, title="SCREEN_TITLE")
    window.set_mouse_visible(True)
    window.show_view(GameView())
    arcade.run()
