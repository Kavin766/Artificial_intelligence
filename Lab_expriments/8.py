class WumpusWorld:
    def __init__(self):
        self.grid_size = 4
        self.agent_pos = (0, 0)  # Starting position of the agent
        self.gold_pos = (2, 2)   # Gold position
        self.wumpus_pos = (1, 0) # Wumpus position
        self.has_gold = False
        self.game_over = False

    def is_safe(self, position):
        """Check if the position is safe (not occupied by Wumpus)."""
        return position != self.wumpus_pos

    def move_agent(self, direction):
        """Move the agent in the specified direction."""
        if self.game_over:
            print("Game over! Cannot move.")
            return

        x, y = self.agent_pos
        new_pos = None

        if direction == "up" and x > 0:
            new_pos = (x - 1, y)
        elif direction == "down" and x < self.grid_size - 1:
            new_pos = (x + 1, y)
        elif direction == "left" and y > 0:
            new_pos = (x, y - 1)
        elif direction == "right" and y < self.grid_size - 1:
            new_pos = (x, y + 1)
        else:
            print("Invalid move!")
            return

        self._update_agent_position(new_pos)

    def _update_agent_position(self, new_pos):
        """Update agent position and check for encounters."""
        if self.is_safe(new_pos):
            self.agent_pos = new_pos
            print(f"Agent moved to {new_pos}")
            if new_pos == self.gold_pos:
                self.pick_up_gold()  # Automatically attempt to grab gold
        else:
            self.game_over = True
            print("Agent encountered the Wumpus! Game over.")

    def pick_up_gold(self):
        """Pick up the gold if the agent is on its position."""
        if self.agent_pos == self.gold_pos:
            self.has_gold = True
            print("Gold picked up!")
        else:
            print("No gold at this position.")

    def check_status(self):
        """Check the current status of the game."""
        if self.has_gold and self.agent_pos == (0, 0):
            return "Agent has the gold and has returned home!"
        elif self.game_over:
            return "Game over! Agent was caught by the Wumpus."
        else:
            return "Agent is exploring."


def main():
    wumpus_world = WumpusWorld()

    # Simulate a series of actions
    actions = [
        ("move", "right"),  # Move to (0, 1)
        ("move", "down"),   # Move to (1, 1)
        ("move", "down"),   # Move to (2, 1)
        ("move", "right"),  # Move to (2, 2) gold position
        # ("pick_up",),      # Not needed as it's automatic now
        ("move", "up"),     # Move to (1, 2)
        ("move", "up"),     # Move to (0, 2)
        ("move", "left"),   # Move to (0, 1)
        ("move", "left")    # Move to (0, 0)
    ]

    for action in actions:
        if action[0] == "move":
            wumpus_world.move_agent(action[1])

        print(wumpus_world.check_status())

        if wumpus_world.game_over or (wumpus_world.has_gold and wumpus_world.agent_pos == (0, 0)):
            break


if __name__ == "__main__":
    main()
