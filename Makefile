all:
	python3 scripts/data_fetch_and_process.py
	python3 scripts/convert_to_final_data.py
	-python3 scripts/fhfa.py  # leading "-": an FHFA outage must not block the Case-Shiller refresh

clean:
	rm -rf data/* /archive/*

.PHONY: clean