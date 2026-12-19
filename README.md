# Skybridge Builders

## Game
Build exactly 18 meters with four panel placements. Enter a player name, start the game, and enter an integer panel ID. Invalid, blank, missing, and already-used IDs cost no turn or bridge length.

## Run
Use Python 3.10 or newer.

```powershell
py game.py
```

Tkinter is required. The game runs offline and does not use the console.

## Controls
- **Start / Replay**: restores the starting BST and player progress.
- **Place Panel**: searches and places the entered panel.
- **Scaffolding**: original power-up; adds 1 meter once after turn 1.
- **Search Entered ID**: displays the BST search path.
- **Show All Traversals**: recomputes preorder, inorder, postorder, and level order.
- **Demonstrate AVL Repair**: builds an AVL demo and shows unchanged inorder.

## Tree rules
The initial panel IDs are inserted in this order: 40, 30, 50, 25, 35, 45, 60. Each node stores the key and its panel length.

1. Each placement deletes that panel from the BST. A duplicate is rejected.
2. After the first placement, panel 47 with a stored length of 4 meters is inserted.
3. Before every placement, inorder is recomputed. The first and last IDs stretch by 1 meter for that turn. Stored lengths remain unchanged.
4. Scaffolding is an original power-up that adds 1 meter once.

## Tests

```powershell
py -m unittest test_bst.py
```
