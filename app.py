import base64, io
import matplotlib
matplotlib.use("Agg")
from matplotlib.figure import Figure
from flask import Flask, render_template, request
from llm import to_sql
from safe_sql import run_query

app = Flask(__name__)

def chart(columns, rows):
    """Create a premium dark-theme bar chart for (label, number) results."""
    if len(columns) != 2 or not 1 < len(rows) <= 30:
        return None
    if not all(isinstance(r[1], (int, float)) for r in rows):
        return None

    # Styling only: chart eligibility and the underlying query data stay unchanged.
    fig = Figure(figsize=(7, 4), facecolor="#0B1728")
    ax = fig.subplots()
    ax.set_facecolor("#101F33")

    labels = [str(r[0]) for r in rows]
    values = [r[1] for r in rows]

    bars = ax.bar(
        labels,
        values,
        color="#31C7E8",
        edgecolor="#75E2F5",
        linewidth=0.7,
        width=0.62,
        zorder=3
    )

    ax.set_ylabel(columns[1], color="#C7D8E8", labelpad=10)
    ax.set_title(
        "Query Results",
        color="#EAF6FF",
        fontsize=13,
        fontweight="bold",
        pad=16
    )

    ax.tick_params(axis="x", colors="#C7D8E8", labelrotation=35, labelsize=9)
    ax.tick_params(axis="y", colors="#AFC3D8", labelsize=9)

    ax.set_axisbelow(True)
    ax.yaxis.grid(True, color="#294057", linestyle="--", linewidth=0.7, alpha=0.8)
    ax.xaxis.grid(False)

    for spine in ax.spines.values():
        spine.set_color("#294057")
        spine.set_linewidth(0.8)

    ax.margins(x=0.08, y=0.16)

    for bar, value in zip(bars, values):
        ax.annotate(
            f"{value:,.0f}" if isinstance(value, int) else f"{value:,.2f}",
            (bar.get_x() + bar.get_width() / 2, bar.get_height()),
            xytext=(0, 5),
            textcoords="offset points",
            ha="center",
            va="bottom",
            color="#EAF6FF",
            fontsize=8,
            fontweight="medium"
        )

    fig.tight_layout(pad=2.0)
    buf = io.BytesIO()
    fig.savefig(
        buf,
        format="png",
        dpi=150,
        facecolor=fig.get_facecolor(),
        bbox_inches="tight"
    )
    return base64.b64encode(buf.getvalue()).decode()

@app.route("/", methods=["GET", "POST"])
def home():
    ctx = {"question": ""}
    if request.method == "POST":
        ctx["question"] = request.form["question"]
        try:
            ctx["sql"] = to_sql(ctx["question"])
            ctx["columns"], ctx["rows"] = run_query(ctx["sql"])
            ctx["chart"] = chart(ctx["columns"], ctx["rows"])
        except Exception as e:
            ctx["error"] = str(e)
    return render_template("index.html", **ctx)

if __name__ == "__main__":
    app.run()
