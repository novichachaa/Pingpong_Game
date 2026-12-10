from pygame import*
"Required classes"

class GameSprite(sprite.sprite):
  def_init_(self, player_image, player_x, player_y, player_speed, wight, height):
    super()._init_()
    self.image = transform.scale(image.load(player_image), (weight, height))
    self.speed = player_speed
    self.rect = self.image.get_rect()
    self.rect.x = player_x
    self.rect.y = player_y

def reset(self):
  window.blit(self.image, (self.rect.x, self.rect.y)

back = (200, 255, 255)
win_width = 600
win_height = 500
window = display.set_mode((win_width, win_height))
window.fill(back)
