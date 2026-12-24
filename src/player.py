import time

import GameEngine
import world

MOVECMD = {"w": "N", "a": "W", "s": "S", "d": "E"}

MOVEDIR: dict[str, tuple[tuple[int, int], str]] = {
    "N": ((0, -1), "S"),
    "S": ((0, 1), "N"),
    "W": ((1, -1), "E"),
    "E": ((1, 1), "W"),
}


class Player:
    def __init__(self):
        self.location = ""
        self.inventory = []
        self.roomCoords = [5, 5]

    def move(self, direction=""):
        d = direction.upper()

        if d in MOVEDIR:
            self.roomCoords[MOVEDIR[d][0][0]] += MOVEDIR[d][0][1]
            if world.WORLD[self.location].matrix[self.roomCoords[0]][
                self.roomCoords[1]
            ] in (1, 4, 5, 6):
                self.roomCoords[MOVEDIR[d][0][0]] -= MOVEDIR[d][0][1]

        if (
            d in world.WORLD[self.location].doorCoords
            and self.roomCoords in world.WORLD[self.location].doorCoords[d]
        ):
            if (
                d in world.WORLD[self.location].exits
                and world.WORLD[self.location].is_Locked[d] == True
            ):
                self.roomCoords[MOVEDIR[d][0][0]] -= MOVEDIR[d][0][1]
                GameEngine.clearScreen()
                print("\033[1;31mArea Locked!\033[0m")
                time.sleep(2)

            elif d in world.WORLD[self.location].exits:
                prvLocation = self.location
                self.location = world.WORLD[self.location].exits[d]
                self.roomCoords[MOVEDIR[d][0][0]] = (
                    world.WORLD[self.location].doorCoords[MOVEDIR[d][1]][
                        world.WORLD[prvLocation].doorCoords[d].index(self.roomCoords)
                    ][MOVEDIR[d][0][0]]
                    + MOVEDIR[d][0][1]
                )

        world.WORLD[self.location].plr = self.roomCoords
        world.WORLD[self.location].render()

    def showInv(self):
        GameEngine.clearScreen()
        print("\033[1;32mPLAYER INVENTORY:\033[0m\n")
        if len(self.inventory) == 0:
            print("\033[1;31mEMPTY!\n\033[0m")
        for i in range(len(self.inventory)):
            print(
                f"\033[1m[{i + 1}]: {self.inventory[i]}\033[0m"
                if len(self.inventory) != 0
                else ""
            )

        q = GameEngine.getChar()
        if q == "i":
            GameEngine.clearScreen()
            self.move()
            return

    def inspect(self):
        GameEngine.clearScreen()
        r = world.WORLD[self.location]
        print(f"\033[1;32m{r.name}: \033[0m\n")
        if len(r.interactables) == 0:
            print("\033[1;31mNothing too special here. Just an empty room.\n\033[0m")
        for i in range(len(r.interactables)):
            print(
                f"\033[1m[{i + 1}]: {list(r.interactables.keys())[i]}\033[0m"
                if len(r.interactables) != 0
                else ""
            )

        q = GameEngine.getChar()
        if q == "l":
            GameEngine.clearScreen()
            self.move()
            return


if __name__ == "__main__":
    p = Player()
    p.location = "00"

    p.move()
    GameEngine.hideCursor()

    while True:
        cmd = GameEngine.getChar()

        if cmd == "q":
            GameEngine.showCursor()
            break

        elif cmd == "i":
            p.showInv()

        elif cmd == "l":
            p.inspect()

        elif cmd in MOVECMD:
            p.move(MOVECMD[cmd])
            time.sleep(0.15)
