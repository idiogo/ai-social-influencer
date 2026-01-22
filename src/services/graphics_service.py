"""Graphics service for generating charts and visualizations."""

from pathlib import Path
from typing import List
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.graph_objects as go
import plotly.io as pio

from config.settings import settings
from src.models.content import GraphicSpec


class GraphicsService:
    """Service for generating data visualizations and graphics."""

    def __init__(self):
        """Initialize the graphics service."""
        self.output_dir = settings.output_dir / "graphics"
        # Set default styling
        sns.set_theme(style="darkgrid")
        plt.rcParams['figure.facecolor'] = 'white'

    def generate_graphic(self, spec: GraphicSpec, output_filename: str) -> Path:
        """Generate a graphic based on specification.

        Args:
            spec: GraphicSpec with type, data, and styling
            output_filename: Output filename

        Returns:
            Path to generated graphic
        """
        output_path = self.output_dir / output_filename

        if spec.type == "bar":
            return self._generate_bar_chart(spec, output_path)
        elif spec.type == "line":
            return self._generate_line_chart(spec, output_path)
        elif spec.type == "pie":
            return self._generate_pie_chart(spec, output_path)
        elif spec.type == "scatter":
            return self._generate_scatter_plot(spec, output_path)
        else:
            raise ValueError(f"Unsupported graphic type: {spec.type}")

    def generate_all_graphics(self, specs: List[GraphicSpec]) -> List[Path]:
        """Generate all graphics from a list of specifications.

        Args:
            specs: List of GraphicSpec objects

        Returns:
            List of paths to generated graphics
        """
        paths = []
        for i, spec in enumerate(specs):
            filename = f"graphic_{i:03d}_{spec.type}.png"
            path = self.generate_graphic(spec, filename)
            paths.append(path)
        return paths

    def _generate_bar_chart(self, spec: GraphicSpec, output_path: Path) -> Path:
        """Generate a bar chart using Plotly."""
        data = spec.data
        fig = go.Figure(data=[
            go.Bar(
                x=data.get("labels", []),
                y=data.get("values", []),
                marker_color='#1f77b4'
            )
        ])

        fig.update_layout(
            title=spec.title,
            title_font_size=24,
            xaxis_title=data.get("x_label", ""),
            yaxis_title=data.get("y_label", ""),
            width=1920,
            height=1080,
            font=dict(size=18)
        )

        pio.write_image(fig, str(output_path))
        return output_path

    def _generate_line_chart(self, spec: GraphicSpec, output_path: Path) -> Path:
        """Generate a line chart using Plotly."""
        data = spec.data
        fig = go.Figure(data=[
            go.Scatter(
                x=data.get("x", []),
                y=data.get("y", []),
                mode='lines+markers',
                line=dict(color='#1f77b4', width=3),
                marker=dict(size=8)
            )
        ])

        fig.update_layout(
            title=spec.title,
            title_font_size=24,
            xaxis_title=data.get("x_label", ""),
            yaxis_title=data.get("y_label", ""),
            width=1920,
            height=1080,
            font=dict(size=18)
        )

        pio.write_image(fig, str(output_path))
        return output_path

    def _generate_pie_chart(self, spec: GraphicSpec, output_path: Path) -> Path:
        """Generate a pie chart using Plotly."""
        data = spec.data
        fig = go.Figure(data=[
            go.Pie(
                labels=data.get("labels", []),
                values=data.get("values", []),
                hole=0.3  # Creates a donut chart
            )
        ])

        fig.update_layout(
            title=spec.title,
            title_font_size=24,
            width=1920,
            height=1080,
            font=dict(size=18)
        )

        pio.write_image(fig, str(output_path))
        return output_path

    def _generate_scatter_plot(self, spec: GraphicSpec, output_path: Path) -> Path:
        """Generate a scatter plot using Plotly."""
        data = spec.data
        fig = go.Figure(data=[
            go.Scatter(
                x=data.get("x", []),
                y=data.get("y", []),
                mode='markers',
                marker=dict(
                    size=12,
                    color=data.get("colors", None),
                    colorscale='Viridis',
                    showscale=True
                )
            )
        ])

        fig.update_layout(
            title=spec.title,
            title_font_size=24,
            xaxis_title=data.get("x_label", ""),
            yaxis_title=data.get("y_label", ""),
            width=1920,
            height=1080,
            font=dict(size=18)
        )

        pio.write_image(fig, str(output_path))
        return output_path
