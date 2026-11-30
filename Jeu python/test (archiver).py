import pygame

class InputBox:
    def __init__(self, rect, font, text_color=(255,255,255), box_color=(0,0,0), active_color=(50,50,50)):
        self.rect = pygame.Rect(rect)
        self.font = font
        self.text = ""
        self.active = True
        self.done = False
        self.text_color = text_color
        self.box_color = box_color
        self.active_color = active_color

    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            self.active = self.rect.collidepoint(event.pos)
        elif event.type == pygame.KEYDOWN and self.active:
            if event.key == pygame.K_RETURN:
                self.done = True
            elif event.key == pygame.K_BACKSPACE:
                self.text = self.text[:-1]
            else:
                # event.unicode contient le caractère tapé (support des accents)
                self.text += event.unicode

    def draw(self, surface):
        color = self.active_color if self.active else self.box_color
        pygame.draw.rect(surface, color, self.rect)
        txt_surf = self.font.render(self.text, True, self.text_color)
        surface.blit(txt_surf, (self.rect.x + 5, self.rect.y + 5))

    def reset(self):
        self.text = ""
        self.done = False



pygame.init()
screen = pygame.display.set_mode((640, 480))
font = pygame.font.Font(None, 32)
input_box = InputBox((50, 200, 540, 40), font)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        input_box.handle_event(event)

    if input_box.done:
        user_text = input_box.text
        print("Received:", user_text)  # remplace input()
        # envoyer le texte à ta logique (Player, Shop...)
        input_box.reset()

    screen.fill((30, 30, 30))
    input_box.draw(screen)
    pygame.display.flip()
    pygame.time.Clock().tick(60)

