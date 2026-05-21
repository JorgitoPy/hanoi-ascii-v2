"""Tower of Hanoi - ASCII v2.

Controles:
- Presiona 1, 2 o 3 para elegir torre origen y luego torre destino.
- No necesitas presionar Enter.
- Presiona q para salir.
"""

from __future__ import annotations

import argparse
import msvcrt
import os
from typing import Dict, List, Optional


TOWERS = ("1", "2", "3")
TowerState = Dict[str, List[int]]


def clear_screen() -> None:
    os.system("cls")


def create_initial_state(disks: int) -> TowerState:
    return {"1": list(range(disks, 0, -1)), "2": [], "3": []}


def disk_at_level(tower: List[int], level_from_top: int, total_levels: int) -> Optional[int]:
    level_from_bottom = total_levels - 1 - level_from_top
    if 0 <= level_from_bottom < len(tower):
        return tower[level_from_bottom]
    return None


def render_disk(disk: Optional[int], width: int) -> str:
    if disk is None:
        return "|".center(width)
    return ("*" * disk).center(width)


def render_board(state: TowerState, disks: int, moves: int, selected: Optional[str], message: str) -> None:
    clear_screen()
    cell_width = max(disks, 3) + 2
    gap = " " * 4

    print("TOWER OF HANOI - ASCII v2")
    print(f"Movimientos: {moves}")
    print("Control: presiona 1,2,3 (origen y destino), q para salir")
    print()

    if selected is None:
        print("Seleccion actual: (ninguna)")
    else:
        print(f"Seleccion actual: torre {selected} (elige destino)")
    print(message)
    print()

    for row in range(disks):
        parts = []
        for tower_id in TOWERS:
            disk = disk_at_level(state[tower_id], row, disks)
            parts.append(render_disk(disk, cell_width))
        print(gap.join(parts))

    print(("-" * cell_width + gap) * 2 + "-" * cell_width)
    print("".join(t.center(cell_width + len(gap)) for t in TOWERS))


def is_valid_move(state: TowerState, source: str, target: str) -> bool:
    if source not in state or target not in state:
        return False
    if source == target:
        return False
    if not state[source]:
        return False
    if not state[target]:
        return True
    return state[source][-1] < state[target][-1]


def apply_move(state: TowerState, source: str, target: str) -> bool:
    if not is_valid_move(state, source, target):
        return False
    state[target].append(state[source].pop())
    return True


def is_won(state: TowerState, disks: int) -> bool:
    return len(state["3"]) == disks


def run_game(disks: int) -> None:
    state = create_initial_state(disks)
    moves = 0
    selected: Optional[str] = None
    message = "Empieza el juego."

    while True:
        render_board(state, disks, moves, selected, message)

        if is_won(state, disks):
            print()
            print(f"Ganaste en {moves} movimientos. Minimo teorico: {2**disks - 1}")
            print("Presiona q para salir.")
            while True:
                key = msvcrt.getwch().lower()
                if key == "q":
                    return

        key = msvcrt.getwch().lower()
        if key == "q":
            return
        if key not in TOWERS:
            message = f"Tecla '{key}' no valida. Usa 1, 2, 3 o q."
            continue

        if selected is None:
            selected = key
            message = f"Origen seleccionado: torre {selected}. Ahora elige destino."
            continue

        source = selected
        target = key
        selected = None

        if apply_move(state, source, target):
            moves += 1
            message = f"Movimiento aplicado: {source} -> {target}"
        else:
            message = f"Movimiento invalido: {source} -> {target}"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Tower of Hanoi ASCII v2.")
    parser.add_argument("--disks", type=int, default=4, help="Cantidad de discos (default: 4).")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    if args.disks < 1:
        raise ValueError("La cantidad de discos debe ser mayor a 0.")
    run_game(args.disks)


if __name__ == "__main__":
    main()
