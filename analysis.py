import marimo

__generated_with = "0.1.0"
app = marimo.App()

@app.cell
def __():
    import marimo as mo
    
    # User Email: 23f3003127@ds.study.iitm.ac.in
    # This notebook demonstrates reactive data flow.
    return mo,

@app.cell
def __(mo):
    # CELL 1: Widget Creation
    # We create a slider widget. This acts as our independent variable.
    slider = mo.ui.slider(start=1, end=50, step=1, label="Select Input (n)")
    return slider,

@app.cell
def __(mo, slider):
    # CELL 2: Interface Display
    # We render the slider using markdown.
    mo.md(
        f"""
        # Interactive Dataset Analysis
        
        Adjust the parameter below to observe the impact on the algorithmic complexity model.
        
        {slider}
        """
    )
    return

@app.cell
def __(slider):
    # CELL 3: Variable Dependency (Calculation)
    # This cell 'listens' to the slider. When the slider moves, this code re-runs.
    n = slider.value
    
    # Calculate dependent variables
    linear_growth = n * 10
    quadratic_growth = n ** 2
    return linear_growth, n, quadratic_growth

@app.cell
def __(linear_growth, mo, n, quadratic_growth):
    # CELL 4: Dynamic Markdown Output
    # This cell depends on the calculations from Cell 3. 
    # It updates the text automatically based on the math above.
    
    mo.md(
        f"""
        ### Analysis Results
        
        For the input **n = {n}**:
        
        * **Linear Growth (10n):** {linear_growth}
        * **Quadratic Growth (n²):** {quadratic_growth}
        
        > The gap between linear and quadratic growth is **{quadratic_growth - linear_growth}**.
        """
    )
    return

if __name__ == "__main__":
    app.run()
