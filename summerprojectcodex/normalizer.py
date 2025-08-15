import pandas as pd
import zipfile
import os
import warnings
import logging

# Columns that must exist in the user portfolio
REQUIRED_COLUMNS = {"ticker", "quantity", "price"}


def normalize_portfolio_df(df: pd.DataFrame) -> pd.DataFrame:
    """Clean portfolio dataframe columns for downstream processing."""
    missing = REQUIRED_COLUMNS - set(df.columns)
    if missing:
        raise ValueError(f"Missing required columns: {missing}")

    if "purchase_date" not in df.columns:
        warnings.warn(
            "purchase_date column missing in portfolio; filling with NaT",
            UserWarning,
        )
        df["purchase_date"] = pd.NaT

    # Trim whitespace from all string columns
    for col in df.select_dtypes(include="object"):
        df[col] = df[col].astype(str).str.strip()

    # Standardize ticker symbols
    if "ticker" in df.columns:
        df["ticker"] = (
            df["ticker"].astype(str)
            .str.upper()
            .str.replace(r"[^A-Z0-9\.]+", "", regex=True)
        )

    # Ensure quantity and price are numeric
    df["quantity"] = pd.to_numeric(df["quantity"], errors="coerce").fillna(0)
    df["price"] = pd.to_numeric(df.get("price"), errors="coerce").fillna(0)

    # Attempt to parse date columns
    for col in df.columns:
        if "date" in col.lower():
            df[col] = pd.to_datetime(df[col], errors="coerce").dt.date

    # Compute total column if missing
    if "total" not in df.columns:
        df["total"] = df["quantity"] * df["price"]
    else:
        df["total"] = pd.to_numeric(df["total"], errors="coerce")
        missing_total = df["total"].isna()
        df.loc[missing_total, "total"] = (
            df.loc[missing_total, "quantity"] * df.loc[missing_total, "price"]
        )

    # Log portfolio summary
    portfolio_value = (df["quantity"] * df["price"]).sum()
    logging.info("Portfolio has %d holdings worth %.2f", len(df), portfolio_value)

    return df


def normalize_csv_file(input_path: str, output_path: str) -> None:
    """Normalize a CSV file and write the cleaned version to ``output_path``."""
    df = pd.read_csv(input_path)
    df = normalize_portfolio_df(df)
    df.to_csv(output_path, index=False)


def load_mock_portfolio(path: str = os.path.join("data", "mock_portfolio.csv")) -> pd.DataFrame:
    """Load and normalize the bundled mock portfolio CSV."""
    df = pd.read_csv(path)
    df = normalize_portfolio_df(df)
    return df


def normalize_zip_file(zip_path: str, output_folder: str):
    """Safely extract and normalize CSV files from ``zip_path`` into ``output_folder``."""
    os.makedirs(output_folder, exist_ok=True)
    normalized_files = []
    with zipfile.ZipFile(zip_path, "r") as zip_ref:
        for member in zip_ref.infolist():
            if member.is_dir():
                continue
            member_path = os.path.realpath(os.path.join(output_folder, member.filename))
            if not member_path.startswith(os.path.realpath(output_folder)):
                raise ValueError("Zip file contains unsafe path")
            zip_ref.extract(member, output_folder)
            if member.filename.endswith(".csv"):
                input_path = os.path.join(output_folder, member.filename)
                output_path = os.path.join(
                    output_folder,
                    f"normalized_{os.path.basename(member.filename)}",
                )
                normalize_csv_file(input_path, output_path)
                normalized_files.append(output_path)
    return normalized_files
