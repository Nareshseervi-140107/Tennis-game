import arcade
WIDTH = 1920
HEIGHT = 1080
class Tennis(arcade.Window):
    def __init__(self):
        super().__init__(WIDTH, HEIGHT, "Tennis Game")
        self.ball_list = arcade.SpriteList()
        self.background_color = arcade.color.BLACK
        self.gameover = False
        self.game_started = False
    def setup(self):
        self.ball_list.clear()
        ball = arcade.Sprite("ball.png", 0.1)
        ball.center_x = WIDTH // 2
        ball.center_y = HEIGHT // 2
        ball.change_x = 5
        ball.change_y = 0
        racket1 = arcade.Sprite("racket.png", 0.4)
        racket1.center_x = WIDTH * 0.1
        racket1.center_y = HEIGHT // 2
        racket2 = arcade.Sprite("racket.png", 0.4)
        racket2.center_x = WIDTH * 0.9
        racket2.center_y = HEIGHT // 2
        self.ball_list.append(ball)
        self.ball_list.append(racket1)
        self.ball_list.append(racket2)
    def on_draw(self):
        self.clear()
        arcade.draw_lbwh_rectangle_outline(20,60,1860,1000,arcade.color.DARK_BROWN,border_width=10)
        arcade.draw_line(WIDTH // 2, 100, WIDTH // 2, HEIGHT - 100, arcade.color.WHITE, 3)
        if self.gameover:
            arcade.draw_text("GAME OVER",WIDTH / 2,HEIGHT / 2,arcade.color.WHITE,font_size=80,anchor_x="center",anchor_y="center")
            return
        if not self.game_started:
            arcade.draw_text("Press SPACE to Start",WIDTH / 2,HEIGHT / 2,arcade.color.WHITE,font_size=60,anchor_x="center",anchor_y="center")
            return
        self.ball_list.draw()
    def on_update(self, delta_time):
        if not self.game_started:
            return
        self.ball_movement()
        ball = self.ball_list[0]
        racket1 = self.ball_list[1]
        racket2 = self.ball_list[2]
        
        # Check collision with racket1
        if arcade.check_for_collision(ball, racket1):
            ball.change_x *= -1
            # Apply force from racket1's movement
            ball.change_y += racket1.change_y * 0.5
        # Check collision with racket2
        elif arcade.check_for_collision(ball, racket2):
            ball.change_x *= -1
            # Apply force from racket2's movement
            ball.change_y += racket2.change_y * 0.5
        
        # Check if ball hits the rectangle outline behind the rackets (game over condition)
        if ball.center_x <= 40 or ball.center_x >= 1880:
            self.gameover = True
        self.keep_in_rectangle(self.ball_list[0])
        self.keep_in_rectangle(self.ball_list[1])
        self.keep_in_rectangle(self.ball_list[2])   
        self.ball_list.update()
    def keep_in_rectangle(self, sprite):
        if sprite.center_x > 1880:
            sprite.center_x = 1880
        if sprite.center_x < 40:
            sprite.center_x = 40
        if sprite.center_y > 1060:
            sprite.center_y = 1060
            # Bounce ball off top boundary
            if sprite == self.ball_list[0]:
                sprite.change_y *= -1
        if sprite.center_y < 100:
            sprite.center_y = 100
            # Bounce ball off bottom boundary
            if sprite == self.ball_list[0]:
                sprite.change_y *= -1
    def on_key_press(self, key, modifiers):
        if key == arcade.key.SPACE:
            if not self.game_started:
                self.game_started = True
        elif key == arcade.key.ESCAPE:
            self.setup()
            self.gameover = False
            self.game_started = False
        elif len(self.ball_list) > 1:
            if key == arcade.key.W:
                self.ball_list[1].change_y = 10
            elif key == arcade.key.S:
                self.ball_list[1].change_y = -10
            elif key == arcade.key.UP:
                self.ball_list[2].change_y = 10
            elif key == arcade.key.DOWN:
                self.ball_list[2].change_y = -10
    def on_key_release(self, key, modifiers):
        if len(self.ball_list) > 1:
            if key == arcade.key.W or key == arcade.key.S:
                self.ball_list[1].change_y = 0
            elif key == arcade.key.UP or key == arcade.key.DOWN:
                self.ball_list[2].change_y = 0
    def ball_movement(self):
        ball = self.ball_list[0]
        if ball.center_y > HEIGHT or ball.center_y < 0:
            ball.center_y = HEIGHT // 2
            ball.change_y *= -1
def main():
    game = Tennis()
    game.setup()
    arcade.run()
if __name__ == "__main__":
    main()