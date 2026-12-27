<a className="gh-badge" href="https://datahub.io/core/house-prices-us"><img src="https://badgen.net/badge/icon/View%20on%20datahub.io/orange?icon=https://datahub.io/datahub-cube-badge-icon.svg&label&scale=1.25" alt="badge" /></a>

By 2026, Miami homes cost four and a half times what they did in 2000, Cleveland homes only twice as much. US house price indexes from two sources: the S&P Cotality Case-Shiller index (formerly S&P CoreLogic Case-Shiller) for the US (monthly since 1975) and 20 metropolitan areas (monthly since 1987, some later), and the Federal Housing Finance Agency (FHFA) House Price Index for the US, its nine census divisions (monthly since 1991) and every state (quarterly since 1975). Both use a repeat-sales method, comparing the prices of the same homes each time they sell.

## What stands out

- **Prices are up by more than half since 2020 on both measures.** Seasonally adjusted, Case-Shiller rose 56% between January 2020 and September 2026, FHFA 60%; both put prices more than three times their 2000 level, before inflation.
- **The two disagree on the crash.** Seasonally adjusted, Case-Shiller fell 26% from its 2007 peak to its 2012 low; FHFA fell 21% from its 2007 peak to its 2011 low. FHFA covers only homes bought with mortgages backed by Fannie Mae and Freddie Mac, so it leaves out most of the subprime lending that collapsed; it also weights every home equally and covers every state, while Case-Shiller gives pricier homes more weight.
- **The Northeast has risen fastest since 2020.** On FHFA's state index, prices rose 88% in Maine and about 80% in Connecticut, New Jersey, Rhode Island and New Hampshire between the first quarter of 2020 and the third quarter of 2026, against 13% in Washington, DC, and 31% in Louisiana.

## Data

The FHFA files are `data/fhfa-monthly.csv` (purchase-only index for the US and census divisions, monthly, seasonally adjusted and not, January 1991 = 100) and `data/fhfa-states.csv` (all-transactions index for the 50 states and DC, quarterly, not seasonally adjusted, first quarter of 1980 = 100). The all-transactions index also uses refinancing appraisals, so it moves more smoothly than the purchase-only index. FHFA indexes cover single-family homes with conventional mortgages bought or guaranteed by Fannie Mae or Freddie Mac, so they leave out cash purchases, homes above the loan limits, FHA and most subprime loans, and condos and co-ops. FHFA asks users to credit "Source: FHFA HPI®".

The Case-Shiller files are described below.

As per the [home page for Indices on S&P website][sp-home] (now hosted at spglobal.com):

> The S&P/Case-Shiller U.S. National Home Price Index is a composite of
> single-family home price indices for the nine U.S. Census divisions and is
> calculated monthly. It is included in the S&P/Case-Shiller Home Price Index
> Series which seeks to measure changes in the total value of all existing
> single-family housing stock.

Documentation of the methodology can be found on the [S&P DJI methodology page][sp-methodology].

Key points are (excerpted from an older edition of the methodology, when the national index was quarterly; it is monthly in these files):

* The indices use the "repeat sales method" of index calculation which uses
  data on properties that have sold at least twice, in order to capture the
  true appreciated value of each specific sales unit.
* The quarterly S&P/Case-Shiller U.S. National Home Price Index aggregates nine
  quarterly U.S. Census division repeat sales indices using a base period a nd
  estimates of the aggregate value of single family housing stock for those periods.
* The S&P/Case - Shiller Home Price Indices originated in the 1980s by Case
  Shiller Weiss's research principals, Karl E. Case and Robert J. Shiller. At
  the time, Case and Shiller developed the repeat sales pricing technique. This
  methodology is recognized as the most reliable means to measure housing price
  movements and is used by other home price ind ex publishers, including the
  Office of Federal Housing Enterprise Oversight (OFHEO)

[sp-home]: https://www.spglobal.com/spdji/en/index-family/indicators/sp-cotality-case-shiller/
[sp-methodology]: https://www.spglobal.com/spdji/en/methodology/article/sp-cotality-case-shiller-home-price-indices-methodology/

## Preparation

To download and process the data, set the `API_KEY` environment variable to a
valid [FRED API key](https://fred.stlouisfed.org/docs/api/api_key.html) and run:

    make

This runs `scripts/data_fetch_and_process.py` (fetches per-series data from the
FRED API into `archive/`) followed by `scripts/convert_to_final_data.py`
(combines the archive files into the final CSVs in `data/`). `scripts/fhfa.py` then downloads FHFA's master file (no key needed) and builds the two FHFA CSVs. A GitHub Action runs `make` every month and commits any change after a data check.

## Data quirks

- **Some city series start after 1987** and are blank before then, in both city files: Phoenix and Minneapolis (from January 1989), Seattle (1990), Atlanta and Detroit (1991), Dallas and the 20-city composite (2000).
- All dates are set to the first day of the month (`YYYY-MM-01`).

This product uses the FRED® API but is not endorsed or certified by the Federal Reserve Bank of St. Louis.

## Source and licence

Case-Shiller: S&P Cotality Case-Shiller Home Price Indices via [FRED](https://fred.stlouisfed.org/release/tables?rid=199&eid=243551). FHFA: Federal Housing Finance Agency, [House Price Index](https://www.fhfa.gov/data/hpi/datasets) master file, retrieved 19 December 2026; FHFA data are a work of the US federal government, in the public domain in the United States.

## License

Any rights of the maintainer are licensed under the PDDL. Exact legal status of
source data (and hence of resulting processe data) is unclear but could have a
presumption of public domain given its factual nature and US provenance.
However, the current application of PDDL is indicative of maintainers
best-guess (and comes with no warranty).

