import sys
import pandas as pd
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget,
    QVBoxLayout, QTextEdit
)
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure

# ——— Sample data ———
data = {
    "Process": ["A", "B"],
    "Mold Preparation":    [644.469167, 700.0],
    "Batch Components":    [506.25,      550.0],
    "Melting":             [2500.0,      2600.0],
    "Electric Arc Furnace":[500.0,       550.0],
    "Diesel Usage":        [515.46,      580.0],
    "Coal":                [213.0,       250.0],
}
df = pd.DataFrame(data)

# ——— Max‐based Normalize each axis to 0–100% ———
axes = [c for c in df.columns if c != "Process"]
df_norm = df.copy()
for ax in axes:
    mx = df[ax].max()
    # simple percentage of the max
    df_norm[ax] = df[ax] / mx * 100

# ——— Build comparison summary ———
summary_lines = []
for ax in axes:
    best = df_norm.loc[df_norm[ax].idxmax(), "Process"]
    worst = df_norm.loc[df_norm[ax].idxmin(), "Process"]
    summary_lines.append(f"{ax}: best → {best}, worst → {worst}")
summary_text = "\n".join(summary_lines)

# ——— PySide6 + Matplotlib UI ———
class ParallelCoordsWidget(QWidget):
    def __init__(self, df_norm, processes, axes, parent=None):
        super().__init__(parent)
        self.df = df_norm
        self.procs = processes
        self.axes = axes
        self._build_ui()

    def _build_ui(self):
        fig = Figure(figsize=(8, 4))
        canvas = FigureCanvas(fig)
        ax = fig.add_subplot(1, 1, 1)
        ax.set_title("Process Comparison", fontsize=14)

        # draw background bands for groups
        group_bounds = {
            "Material\nCarbon Emissions": (0, 2),
            "Process\nCarbon Emission":    (2, 4),
            "Energy\nCarbon Emission":     (4, 6),
        }
        colors = ["#cce5ff", "#d4edda", "#f8d7da"]
        for (grp, (start, end)), col in zip(group_bounds.items(), colors):
            ax.axvspan(start - 0.5, end - 0.5, facecolor=col, alpha=0.4)
            ax.text((start+end)/2 - 0.5, 105, grp,
                    ha="center", va="bottom",
                    fontsize=10, fontweight="bold")

        # draw the axes
        x = list(range(len(self.axes)))
        for xi in x:
            ax.axvline(xi, color="gray", linewidth=1)

        # plot each process
        for proc in self.procs:
            y = self.df.loc[self.df["Process"]==proc, self.axes].values.flatten()
            ax.plot(x, y, marker="o", linewidth=2,
                    label=f"Process {proc}")

        ax.set_xticks(x)
        ax.set_xticklabels(self.axes, rotation=30, ha="right")
        ax.set_ylim(0, 110)
        ax.set_ylabel("Normalized (%)")
        ax.legend(loc="upper right")
        fig.tight_layout()

        lay = QVBoxLayout(self)
        lay.addWidget(canvas)

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Parallel Coordinates Comparison")
        cw = QWidget()
        vlay = QVBoxLayout(cw)

        pcw = ParallelCoordsWidget(df_norm, df_norm["Process"], axes)
        vlay.addWidget(pcw)

        txt = QTextEdit()
        txt.setReadOnly(True)
        txt.setPlainText(summary_text)
        vlay.addWidget(txt)

        self.setCentralWidget(cw)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    w = MainWindow()
    w.resize(900, 600)
    w.show()
    sys.exit(app.exec())
