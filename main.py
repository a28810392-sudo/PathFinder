import tkinter as tk
from tkinter import ttk
from grid import Grid
from algorithms import bfs, dfs, dijkstra, astar
from metrics import measure


class PathFinder:
    def __init__(self, root):
        self.root = root
        self.root.title("PathFinder")
        self.root.geometry("1080x780")
        self.root.resizable(False, False)
        self.root.configure(bg="#eef1f5")

        self.algorithms = {
            "BFS": bfs,
            "DFS": dfs,
            "Dijkstra": dijkstra,
            "A*": astar
        }

        self.selected = tk.StringVar(value="BFS")
        self.speed = tk.IntVar(value=10)
        self.mode = tk.StringVar(value="wall")

        self.animation_id = None

        self.create_header()
        self.create_toolbar()
        self.create_workspace()
        self.create_footer()

    def create_header(self):
        header = tk.Frame(self.root, bg="#23354d")
        header.pack(fill="x")

        tk.Label(
            header,
            text="PathFinder",
            font=("Arial", 23, "bold"),
            bg="#23354d",
            fg="white"
        ).pack(side="left", padx=20, pady=15)

        tk.Label(
            header,
            text="Pathfinding Algorithm Visualizer",
            font=("Arial", 11),
            bg="#23354d",
            fg="#dce3eb"
        ).pack(side="right", padx=20)

    def create_toolbar(self):
        toolbar = tk.Frame(self.root, bg="#eef1f5")
        toolbar.pack(fill="x", padx=15, pady=12)

        ttk.Label(toolbar, text="搜尋演算法").pack(
            side="left", padx=5
        )

        ttk.Combobox(
            toolbar,
            textvariable=self.selected,
            values=list(self.algorithms),
            state="readonly",
            width=12
        ).pack(side="left", padx=5)

        buttons = [
            ("開始搜尋", self.run),
            ("比較演算法", self.compare),
            ("隨機障礙", self.random_walls),
            ("隨機權重", self.random_weights),
            ("清除搜尋", self.clear_search),
            ("重置地圖", self.reset)
        ]

        for text, command in buttons:
            ttk.Button(
                toolbar,
                text=text,
                command=command
            ).pack(side="left", padx=4)

    def create_workspace(self):
        workspace = tk.Frame(self.root, bg="#eef1f5")
        workspace.pack(fill="both", expand=True, padx=20)

        self.grid = Grid(workspace)
        self.grid.pack(side="left", anchor="n")

        sidebar = tk.Frame(
            workspace,
            bg="white",
            width=300
        )
        sidebar.pack(
            side="right",
            fill="both",
            expand=True,
            padx=(15, 0)
        )

        tk.Label(
            sidebar,
            text="地圖設定",
            font=("Arial", 15, "bold"),
            bg="white"
        ).pack(anchor="w", padx=15, pady=(15, 8))

        modes = [
            ("設定起點", "start"),
            ("設定終點", "end"),
            ("新增障礙物", "wall"),
            ("新增高成本地形", "weight"),
            ("清除地形", "erase")
        ]

        for text, value in modes:
            tk.Radiobutton(
                sidebar,
                text=text,
                variable=self.mode,
                value=value,
                command=self.change_mode,
                bg="white"
            ).pack(anchor="w", padx=15)

        ttk.Separator(sidebar).pack(
            fill="x", padx=15, pady=15
        )

        tk.Label(
            sidebar,
            text="搜尋結果",
            font=("Arial", 15, "bold"),
            bg="white"
        ).pack(anchor="w", padx=15)

        self.result = tk.Label(
            sidebar,
            text="尚未開始搜尋",
            font=("Arial", 12),
            justify="left",
            anchor="w",
            bg="white",
            fg="#344054"
        )
        self.result.pack(
            fill="x", padx=15, pady=15
        )

        ttk.Separator(sidebar).pack(
            fill="x", padx=15, pady=5
        )

        tk.Label(
            sidebar,
            text="動畫速度",
            bg="white"
        ).pack(pady=(10, 0))

        tk.Scale(
            sidebar,
            from_=1,
            to=50,
            variable=self.speed,
            orient="horizontal",
            bg="white",
            highlightthickness=0
        ).pack(fill="x", padx=15)

    def create_footer(self):
        footer = tk.Frame(self.root, bg="#23354d")
        footer.pack(fill="x", side="bottom")

        legends = [
            ("起點", "#48a868"),
            ("終點", "#e05b5b"),
            ("障礙物", "#344054"),
            ("高成本地形", "#c4a484"),
            ("已搜尋", "#9bc5eb"),
            ("搜尋路徑", "#f5d76e")
        ]

        for text, color in legends:
            tk.Label(
                footer,
                text="■",
                fg=color,
                bg="#23354d",
                font=("Arial", 16)
            ).pack(side="left", padx=(15, 3), pady=8)

            tk.Label(
                footer,
                text=text,
                fg="white",
                bg="#23354d"
            ).pack(side="left")

    def change_mode(self):
        self.grid.mode = self.mode.get()

    def stop_animation(self):
        if self.animation_id is not None:
            self.root.after_cancel(self.animation_id)
            self.animation_id = None

        self.grid.busy = False

    def clear_search(self):
        self.stop_animation()
        self.grid.refresh()
        self.result.config(text="尚未開始搜尋")

    def reset(self):
        self.clear_search()
        self.grid.reset()

    def random_walls(self):
        self.clear_search()
        self.grid.random_walls()

    def random_weights(self):
        self.clear_search()
        self.grid.random_weights()

    def run(self):
        self.clear_search()

        name = self.selected.get()
        algorithm = self.algorithms[name]

        visited, path, result = measure(
            algorithm,
            self.grid.data,
            self.grid.start,
            self.grid.end
        )

        self.grid.busy = True

        length = result["length"]
        cost = result["cost"]

        if not path:
            length = "無路徑"
            cost = "-"

        self.result.config(
            text=(
                f"演算法：{name}\n\n"
                f"搜尋時間：{result['time']} ms\n\n"
                f"搜尋節點：{result['visited']}\n\n"
                f"路徑長度：{length}\n\n"
                f"移動成本：{cost}"
            )
        )

        self.animate(visited, path, 0)

    def animate(self, visited, path, index):
        if index < len(visited):
            node = visited[index]

            if node not in (self.grid.start, self.grid.end):
                self.grid.paint(node, "#9bc5eb")

            delay = max(1, 51 - self.speed.get())

            self.animation_id = self.root.after(
                delay,
                self.animate,
                visited,
                path,
                index + 1
            )

        else:
            for node in path:
                if node not in (self.grid.start, self.grid.end):
                    self.grid.paint(node, "#f5d76e")

            self.grid.busy = False
            self.animation_id = None

    def compare(self):
        self.stop_animation()

        window = tk.Toplevel(self.root)
        window.title("演算法比較")
        window.geometry("740x300")

        columns = (
            "algorithm",
            "time",
            "visited",
            "length",
            "cost"
        )

        table = ttk.Treeview(
            window,
            columns=columns,
            show="headings",
            height=5
        )

        headings = [
            "演算法",
            "時間 (ms)",
            "搜尋節點",
            "路徑長度",
            "移動成本"
        ]

        for column, heading in zip(columns, headings):
            table.heading(column, text=heading)
            table.column(column, width=130, anchor="center")

        for name, algorithm in self.algorithms.items():
            visited, path, result = measure(
                algorithm,
                self.grid.data,
                self.grid.start,
                self.grid.end
            )

            table.insert(
                "",
                "end",
                values=(
                    name,
                    result["time"],
                    result["visited"],
                    result["length"] if path else "-",
                    result["cost"] if path else "-"
                )
            )

        table.pack(fill="x", padx=15, pady=20)

        ttk.Label(
            window,
            text="使用相同地圖、起點與終點進行比較"
        ).pack(pady=5)


if __name__ == "__main__":
    root = tk.Tk()
    app = PathFinder(root)
    root.mainloop()
