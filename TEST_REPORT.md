# Test Report

## Automated BST tests

Command:

```powershell
py -m unittest test_bst.py
```

Result: 4 tests passed.

Coverage:
- Required preorder, inorder, postorder, level-order, search, minimum, maximum, height, and root balance factor.
- Insert 47, duplicate rejection, the 25, 30, and 40 deletion sequence, and root change.
- Invalid search and delete behavior.
- AVL inorder preservation.
- Exact 18-meter completion sets the victory state, WIN result, and schedules the victory pop-up.

## Required tree sequence

The page 4 sequence is verified by `BSTTest.test_insert_duplicate_and_delete_sequence`:

1. Insert 47.
2. Reject duplicate 47.
3. Delete 25.
4. Delete 30.
5. Delete 40.
6. Final inorder: 35, 45, 47, 50, 60.
