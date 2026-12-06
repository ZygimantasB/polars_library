import marimo

__generated_with = "0.26.1"
app = marimo.App(width="full")


@app.cell
def _():
    import marimo as mo
    import polars as pl

    return (pl,)


@app.cell
def _():
    df_path = r'/mnt/samsung/Datasets/pcap_files/2026-11-25-seven-days-of-scans-and-probes-and-traffic-hitting-my-web-server.parquet'
    return (df_path,)


@app.cell
def _(df_path, pl):
    df = pl.scan_parquet(df_path)
    return (df,)


@app.cell
def _(df):
    df.collect()


if __name__ == "__main__":
    app.run()
