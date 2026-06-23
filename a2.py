# DO NOT modify or add any import statements
from support import *

# Name: Tushar Kalaskar
# Student Number: 50183159
# Favorite Box: Blue
# -----------------------------------------------------------------------------

CRATE_WEIGHT_CHARS = '0123456789'
STRENGTH_EFFECT_VALUE = 2
MOVE_EFFECT_VALUE = 5
FANCY_MOVE_EFFECT_VALUE = 2


class Tile:
    """Base class for all maze tiles.

    The base tile is non-blocking and is represented by the generic tile
    character. Subclasses specialise this behaviour by changing the stored
    type character and, for walls, the blocking state.
    """

    def __init__(self) -> None:
        """Initialise a generic, non-blocking tile."""
        self._type = TILE
        self._blocking = False

    def __str__(self) -> str:
        """Return the single character used to display this tile."""
        return self._type

    def __repr__(self) -> str:
        """Return a string that recreates this tile in a Python REPL."""
        return 'Tile()'

    def get_type(self) -> str:
        """Return the single character representing this tile type."""
        return self._type

    def is_blocking(self) -> bool:
        """Return whether this tile blocks movement."""
        return self._blocking


class Floor(Tile):
    """A non-blocking floor tile that entities may occupy."""

    def __init__(self) -> None:
        """Initialise a floor tile."""
        super().__init__()
        self._type = FLOOR

    def __repr__(self) -> str:
        """Return a string that recreates this floor tile."""
        return 'Floor()'


class Wall(Tile):
    """A blocking wall tile that entities cannot pass through."""

    def __init__(self) -> None:
        """Initialise a wall tile."""
        super().__init__()
        self._type = WALL
        self._blocking = True

    def __repr__(self) -> str:
        """Return a string that recreates this wall tile."""
        return 'Wall()'


class Goal(Tile):
    """A non-blocking goal tile that can be filled by a crate."""

    def __init__(self) -> None:
        """Initialise an unfilled goal tile."""
        super().__init__()
        self._type = GOAL
        self._filled = False

    def __str__(self) -> str:
        """Return ``X`` when filled, or ``G`` when unfilled."""
        if self._filled:
            return FILLED_GOAL
        return self._type

    def __repr__(self) -> str:
        """Return a string that recreates this goal tile."""
        return 'Goal()'

    def is_filled(self) -> bool:
        """Return whether this goal is currently filled."""
        return self._filled

    def fill(self) -> None:
        """Mark this goal as filled."""
        self._filled = True

    def unfill(self) -> None:
        """Mark this goal as unfilled."""
        self._filled = False


class Entity:
    """Base class for movable or collectable objects in the maze."""

    def __init__(self, position: Position) -> None:
        """Initialise an entity at the given ``(row, column)`` position."""
        self._position = position
        self._type = ENTITY

    def __str__(self) -> str:
        """Return the single character used to display this entity."""
        return self._type

    def __repr__(self) -> str:
        """Return a string that recreates this entity."""
        return f'Entity({self._position})'

    def get_type(self) -> str:
        """Return the single character representing this entity type."""
        return self._type

    def get_position(self) -> Position:
        """Return this entity's current position."""
        return self._position

    def set_position(self, new_pos: Position) -> None:
        """Move this entity to ``new_pos``."""
        self._position = new_pos


class Potion(Entity):
    """Base class for collectable potion entities."""

    def __init__(self, position: Position) -> None:
        """Initialise a potion at the given position."""
        super().__init__(position)
        self._type = POTION

    def __repr__(self) -> str:
        """Return a string that recreates this potion."""
        return f'Potion({self._position})'

    def effect(self) -> dict[str, int]:
        """Return this potion's effects as an effect-name dictionary."""
        return {}


class StrengthPotion(Potion):
    """A potion that increases the player's strength."""

    def __init__(self, position: Position) -> None:
        """Initialise a strength potion at the given position."""
        super().__init__(position)
        self._type = STRENGTH_POTION

    def __repr__(self) -> str:
        """Return a string that recreates this strength potion."""
        return f'StrengthPotion({self._position})'

    def effect(self) -> dict[str, int]:
        """Return the strength effect applied by this potion."""
        return {STRENGTH: STRENGTH_EFFECT_VALUE}


class MovePotion(Potion):
    """A potion that increases the player's remaining moves."""

    def __init__(self, position: Position) -> None:
        """Initialise a move potion at the given position."""
        super().__init__(position)
        self._type = MOVE_POTION

    def __repr__(self) -> str:
        """Return a string that recreates this move potion."""
        return f'MovePotion({self._position})'

    def effect(self) -> dict[str, int]:
        """Return the move effect applied by this potion."""
        return {MOVE: MOVE_EFFECT_VALUE}


class FancyPotion(Potion):
    """A potion that increases both strength and remaining moves."""

    def __init__(self, position: Position) -> None:
        """Initialise a fancy potion at the given position."""
        super().__init__(position)
        self._type = FANCY_POTION

    def __repr__(self) -> str:
        """Return a string that recreates this fancy potion."""
        return f'FancyPotion({self._position})'

    def effect(self) -> dict[str, int]:
        """Return the strength and move effects applied by this potion."""
        return {
            STRENGTH: STRENGTH_EFFECT_VALUE,
            MOVE: FANCY_MOVE_EFFECT_VALUE,
        }


class Crate(Entity):
    """A pushable entity with an associated weight."""

    def __init__(self, position: Position, weight: int) -> None:
        """Initialise a crate of ``weight`` at the given position."""
        super().__init__(position)
        self._type = CRATE
        self._weight = weight
        self._strength = weight

    def __str__(self) -> str:
        """Return this crate's weight as a display character."""
        return str(self._weight)

    def __repr__(self) -> str:
        """Return a string that recreates this crate."""
        return f'Crate({self._position}, {self._weight})'

    def get_weight(self) -> int:
        """Return this crate's weight."""
        return self._weight

    def get_strength(self) -> int:
        """Return the strength required to push this crate."""
        return self._weight


class Player(Entity):
    """The entity controlled by the player."""

    def __init__(
        self,
        position: Position,
        strength: int,
        moves_remaining: int
    ) -> None:
        """Initialise a player with position, strength, and moves."""
        super().__init__(position)
        self._type = PLAYER
        self._strength = strength
        self._moves_remaining = moves_remaining

    def __repr__(self) -> str:
        """Return a string that recreates this player."""
        return (
            f'Player({self._position}, {self._strength}, '
            f'{self._moves_remaining})'
        )

    def get_strength(self) -> int:
        """Return the player's current strength."""
        return self._strength

    def add_strength(self, strength: int) -> None:
        """Add ``strength`` to the player's current strength."""
        self._strength += strength

    def get_moves_remaining(self) -> int:
        """Return the player's number of remaining moves."""
        return self._moves_remaining

    def add_moves_remaining(self, moves: int) -> None:
        """Add ``moves`` to the player's remaining move count."""
        self._moves_remaining += moves

    def apply_effect(self, potion_effect: dict[str, int]) -> None:
        """Apply supported potion effects to this player.

        Unknown effect names are ignored, matching the assignment table of
        supported effects.
        """
        self.add_strength(potion_effect.get(STRENGTH, 0))
        self.add_moves_remaining(potion_effect.get(MOVE, 0))


POTION_CLASSES = {
    STRENGTH_POTION: StrengthPotion,
    MOVE_POTION: MovePotion,
    FANCY_POTION: FancyPotion,
}


def _make_filled_goal() -> Goal:
    """Return a goal tile that starts filled."""
    goal = Goal()
    goal.fill()
    return goal


def _read_tile(
    symbol: str,
    position: Position,
    player_stats: tuple[int, int]
) -> tuple[Tile, Entity | None, Player | None]:
    """Convert one level-file symbol into a tile, entity, and player.

    The returned entity is ``None`` when the symbol does not represent a
    non-player entity. The returned player is ``None`` except for the player's
    starting symbol.
    """
    strength, moves_remaining = player_stats

    if symbol == WALL:
        return Wall(), None, None
    if symbol == GOAL:
        return Goal(), None, None
    if symbol == FILLED_GOAL:
        return _make_filled_goal(), None, None
    if symbol == PLAYER:
        return Floor(), None, Player(position, strength, moves_remaining)
    if symbol in CRATE_WEIGHT_CHARS:
        return Floor(), Crate(position, int(symbol)), None
    if symbol in POTION_CLASSES:
        return Floor(), POTION_CLASSES[symbol](position), None
    return Floor(), None, None


def read_file(maze_file: str) -> tuple[Maze, list[Entity], Player]:
    """Read a maze file and return its maze, non-player entities, and player.

    The first line contains the player's starting strength and remaining moves.
    Remaining lines contain the rectangular maze layout. Non-player entities
    are returned in row-major entity order.
    """
    with open(maze_file, 'r') as file:
        lines = file.readlines()

    strength, moves_remaining = lines[0].split()
    player_stats = (int(strength), int(moves_remaining))

    maze = []
    entities = []
    player = None

    for row_index, line in enumerate(lines[1:]):
        tile_row = []

        for col_index, symbol in enumerate(line.rstrip('\n')):
            position = (row_index, col_index)
            tile, entity, possible_player = _read_tile(
                symbol,
                position,
                player_stats,
            )
            tile_row.append(tile)

            if entity is not None:
                entities.append(entity)
            if possible_player is not None:
                player = possible_player

        maze.append(tile_row)

    return maze, entities, player


class SokobanModel:
    """Maintain the game state and apply Sokoban movement logic."""

    def __init__(
        self,
        maze: Maze,
        entities: list[Entity],
        player: Player
    ) -> None:
        """Initialise the model using the provided game objects."""
        self._maze = maze
        self._entities = self._normalise_entities(entities)
        self._player = player

    def get_maze(self) -> Maze:
        """Return this model's maze."""
        return self._maze

    def get_entities(self) -> list[Entity]:
        """Return this model's non-player entities in entity order."""
        return self._entities

    def get_player(self) -> Player:
        """Return this model's player."""
        return self._player

    def entity_positions(self) -> dict[Position, Entity]:
        """Return a mapping from each entity position to its entity."""
        positions = {}
        for entity in self._entities:
            positions[entity.get_position()] = entity
        return positions

    def get_entity_at(self, position: Position) -> Entity | None:
        """Return the non-player entity at ``position``, if present."""
        return self._entity_at(position)

    def has_lost(self) -> bool:
        """Return whether the player is out of moves without winning."""
        return self._player.get_moves_remaining() <= 0 and not self.has_won()

    def has_won(self) -> bool:
        """Return whether all goal tiles in the maze are filled."""
        for row in self._maze:
            for tile in row:
                if isinstance(tile, Goal) and not tile.is_filled():
                    return False
        return True

    def shove_crate(self, crate: Crate, direction: str) -> bool:
        """Try to move ``crate`` one square in ``direction``.

        A crate only moves when the direction is valid, the destination tile is
        open, there is no entity at the destination, and the player has enough
        strength to push the crate.
        """
        destination = self._adjacent_position(crate.get_position(), direction)

        if destination is None:
            return False
        if not self._can_move_entity_to(destination):
            return False
        if self._player.get_strength() < crate.get_weight():
            return False

        old_position = crate.get_position()
        crate.set_position(destination)
        self._update_goal_fill(old_position, destination)
        return True

    def attempt_move(self, direction: str) -> bool:
        """Try to move the player one square in ``direction``.

        Returns ``True`` only if the player reaches a new position. A
        successful move may collect a potion or push a crate, and costs exactly
        one move.
        """
        destination = self._adjacent_position(
            self._player.get_position(),
            direction,
        )

        if destination is None:
            return False
        if not self._is_open_tile(destination):
            return False
        if not self._resolve_entity_at(destination, direction):
            return False

        self._player.set_position(destination)
        self._player.add_moves_remaining(-1)
        return True

    def _normalise_entities(self, entities: list[Entity]) -> list[Entity]:
        """Return ``entities`` as a list while preserving entity order."""
        if isinstance(entities, list):
            return entities
        if entities is None:
            return []
        return [entities]

    def _normalise_direction(self, direction: str) -> str:
        """Return a lower-case direction command."""
        return direction.lower()

    def _direction_delta(self, direction: str) -> Position | None:
        """Return the row-column delta for ``direction``, or ``None``."""
        direction = self._normalise_direction(direction)

        if 'DIRECTION_DELTAS' in globals():
            return DIRECTION_DELTAS.get(direction)
        if direction == UP:
            return (-1, 0)
        if direction == DOWN:
            return (1, 0)
        if direction == LEFT:
            return (0, -1)
        if direction == RIGHT:
            return (0, 1)
        return None

    def _adjacent_position(
        self,
        position: Position,
        direction: str
    ) -> Position | None:
        """Return the position one square away in ``direction``."""
        delta = self._direction_delta(direction)
        if delta is None:
            return None

        row_delta, col_delta = delta
        row, col = position
        return row + row_delta, col + col_delta

    def _is_inside_maze(self, position: Position) -> bool:
        """Return whether ``position`` lies within the maze bounds."""
        row, col = position
        return 0 <= row < len(self._maze) and 0 <= col < len(self._maze[row])

    def _is_open_tile(self, position: Position) -> bool:
        """Return whether ``position`` is in bounds and not blocking."""
        if not self._is_inside_maze(position):
            return False

        row, col = position
        return not self._maze[row][col].is_blocking()

    def _can_move_entity_to(self, position: Position) -> bool:
        """Return whether an entity may move to ``position``."""
        if not self._is_open_tile(position):
            return False
        if self._entity_at(position) is not None:
            return False
        return position != self._player.get_position()

    def _entity_at(self, position: Position) -> Entity | None:
        """Return the non-player entity at ``position``, if one exists."""
        for entity in self._entities:
            if entity.get_position() == position:
                return entity
        return None

    def _resolve_entity_at(self, position: Position, direction: str) -> bool:
        """Handle an entity at the player's destination, if present."""
        entity = self._entity_at(position)

        if entity is None:
            return True
        if isinstance(entity, Crate):
            return self.shove_crate(entity, direction)
        if isinstance(entity, Potion):
            self._player.apply_effect(entity.effect())
            self._entities.remove(entity)
            return True
        return False

    def _goal_at(self, position: Position) -> Goal | None:
        """Return the goal at ``position``, if that tile is a goal."""
        if not self._is_inside_maze(position):
            return None

        row, col = position
        tile = self._maze[row][col]
        if isinstance(tile, Goal):
            return tile
        return None

    def _update_goal_fill(
        self,
        old_position: Position,
        new_position: Position
    ) -> None:
        """Update goal fill states for a crate move."""
        old_goal = self._goal_at(old_position)
        new_goal = self._goal_at(new_position)

        if old_goal is not None:
            old_goal.unfill()
        if new_goal is not None:
            new_goal.fill()


class Sokoban:
    """Text controller for a complete game of Fancier Sokoban."""

    def __init__(self, maze_file: str) -> None:
        """Load ``maze_file`` and construct the model for the game."""
        maze, entities, player = read_file(maze_file)
        self._model = SokobanModel(maze, entities, player)

    def display(self) -> None:
        """Print the current game state."""
        display_game(
            self._model.get_maze(),
            self._model.entity_positions(),
            self._model.get_player(),
        )

    def play(self) -> None:
        """Run the game loop until the player wins, loses, or quits."""
        self.display()

        while not self._model.has_won() and not self._model.has_lost():
            move = input(MOVE_PROMPT)

            if move.lower() == QUIT:
                return
            if not self._model.attempt_move(move):
                print(INVALID_MSG)

            self.display()

        if self._model.has_won():
            print(WIN_MSG)
        else:
            print(LOSE_MSG)


def play_game(file: str) -> None:
    """Construct and play one Sokoban game from ``file``."""
    game = Sokoban(file)
    game.play()


def main() -> None:
    """Run a default level for manual testing."""
    play_game('levels/level1.txt')


if __name__ == '__main__':
    main()
