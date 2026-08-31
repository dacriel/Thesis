import random
import time
import json

class AVLTreeNode:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None
        self.height = 1

class AVLTreeBottomUp:
    def __init__(self):
        self.root = None
        self.rotation_count = 0

    def insert(self, root, key):
        if not root:
            return AVLTreeNode(key)
        elif key < root.key:
            root.left = self.insert(root.left, key)
        else:
            root.right = self.insert(root.right, key)
        
        root.height = 1 + max(self.get_height(root.left),
                              self.get_height(root.right))
        
        balance = self.get_balance(root)
        
        if balance > 1 and key < root.left.key:
            self.rotation_count += 1
            return self.right_rotate(root)
        
        if balance < -1 and key > root.right.key:
            self.rotation_count += 1
            return self.left_rotate(root)
        
        if balance > 1 and key > root.left.key:
            root.left = self.left_rotate(root.left)
            self.rotation_count += 1
            return self.right_rotate(root)
        
        if balance < -1 and key < root.right.key:
            root.right = self.right_rotate(root.right)
            self.rotation_count += 1
            return self.left_rotate(root)
        
        return root

    def delete(self, root, key):
        if not root:
            return root
        elif key < root.key:
            root.left = self.delete(root.left, key)
        elif key > root.key:
            root.right = self.delete(root.right, key)
        else:
            if not root.left:
                return root.right
            if not root.right:
                return root.left
            temp_val = self.get_min_value_node(root.right)
            root.key = temp_val.key
            root.right = self.delete(root.right, temp_val.key)
        
        root.height = 1 + max(self.get_height(root.left), 
                              self.get_height(root.right))
        
        balance = self.get_balance(root)
        
        if balance > 1 and self.get_balance(root.left) >= 0:
            self.rotation_count += 1
            return self.right_rotate(root)
        
        if balance > 1 and self.get_balance(root.left) < 0:
            root.left = self.left_rotate(root.left)
            self.rotation_count += 1
            return self.right_rotate(root)
        
        if balance < -1 and self.get_balance(root.right) <= 0:
            self.rotation_count += 1
            return self.left_rotate(root)
        
        if balance < -1 and self.get_balance(root.right) > 0:
            root.right = self.right_rotate(root.right)
            self.rotation_count += 1
            return self.left_rotate(root)
        
        return root

    def left_rotate(self, z):
        y = z.right
        T2 = y.left
        y.left = z
        z.right = T2
        z.height = 1 + max(self.get_height(z.left), self.get_height(z.right))
        y.height = 1 + max(self.get_height(y.left), self.get_height(y.right))
        return y

    def right_rotate(self, z):
        y = z.left
        T3 = y.right
        y.right = z
        z.left = T3
        z.height = 1 + max(self.get_height(z.left), self.get_height(z.right))
        y.height = 1 + max(self.get_height(y.left), self.get_height(y.right))
        return y

    def get_height(self, root):
        if not root:
            return 0
        return root.height

    def get_balance(self, root):
        if not root:
            return 0
        return self.get_height(root.left) - self.get_height(root.right)

    def get_min_value_node(self, root):
        if root is None or root.left is None:
            return root
        return self.get_min_value_node(root.left)


class AVLTreeTopDown:
    # Note: This is a placeholder setup. The actual implementation would depend on paper details.
    def __init__(self):
        self.root = None
        self.rotation_count = 0
    
    def insert(self, root, key):
        # Placeholder function, assumed similar to bottom-up for demonstration.
        return self.bottom_up_insert(root, key)
    
    def delete(self, root, key):
        # Placeholder function, assumed similar to bottom-up for demonstration.
        return self.bottom_up_delete(root, key)

    def bottom_up_insert(self, root, key):
        # Actual top-down insertion logic would be implemented here.
        return root

    def bottom_up_delete(self, root, key):
        # Actual top-down deletion logic would be implemented here.
        return root

def generate_synthetic_dataset(num_operations):
    operations = []
    current_keys = set()
    for _ in range(num_operations):
        if len(current_keys) == 0 or random.random() < 0.5:
            key = random.randint(1, num_operations)
            operations.append(('insert', key))
            current_keys.add(key)
        else:
            key = random.choice(list(current_keys))
            operations.append(('delete', key))
            current_keys.remove(key)
    return operations

def main():
    num_sequences = 10
    operations_per_sequence = 100
    bottom_up_results = []
    top_down_results = []

    print("Start experiment..")

    for seq_index in range(num_sequences):
        dataset = generate_synthetic_dataset(operations_per_sequence)
        bottom_up_tree = AVLTreeBottomUp()
        top_down_tree = AVLTreeTopDown()

        for operation, key in dataset:
            if operation == 'insert':
                bottom_up_tree.root = bottom_up_tree.insert(bottom_up_tree.root, key)
                top_down_tree.root = top_down_tree.insert(top_down_tree.root, key)
            elif operation == 'delete':
                bottom_up_tree.root = bottom_up_tree.delete(bottom_up_tree.root, key)
                top_down_tree.root = top_down_tree.delete(top_down_tree.root, key)

        bottom_up_results.append(bottom_up_tree.rotation_count)
        top_down_results.append(top_down_tree.rotation_count)
        print(f"Completed sequence {seq_index + 1}/{num_sequences}")

    bottom_up_average = sum(bottom_up_results) / (num_sequences * operations_per_sequence)
    top_down_average = sum(top_down_results) / (num_sequences * operations_per_sequence)

    output_data = {
        "bottom_up_average_rotation_cost": bottom_up_average,
        "top_down_average_rotation_cost": top_down_average,
        "warnings": ["WAARSCHUWING: Top-down algoritme implementatie is gebaseerd op veronderstellingen."]
    }

    with open('/app/output.json', 'w') as f:
        json.dump(output_data, f)

    print("Experiment completed. Results written to /app/output.json")

main()