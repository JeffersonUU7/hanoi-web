import asyncio
import sys
import traceback

import pygame


async def main():
    try:
        from ui.gui import HanoiGUI

        # En el navegador (WebAssembly) se desactiva el sonido generado por
        # código: es lento y puede romper la carga.
        if sys.platform == "emscripten":
            def _sin_sonido(self):
                self.sounds = {}
                self.audio_ok = False
            HanoiGUI._init_sounds = _sin_sonido

        await HanoiGUI().run_async()
    except Exception:
        # Si algo falla, el error se ve en pantalla en vez de quedar en gris.
        err = traceback.format_exc()
        print(err)
        pygame.init()
        screen = pygame.display.set_mode((960, 640))
        font = pygame.font.Font(None, 22)
        lines = err.splitlines()[-22:]
        while True:
            screen.fill((40, 0, 0))
            for i, line in enumerate(lines):
                screen.blit(font.render(line[:110], True, (255, 255, 255)),
                            (10, 10 + i * 26))
            pygame.display.flip()
            pygame.event.pump()
            await asyncio.sleep(0)

asyncio.run(main())
