.PHONY: unit integration
unit:
ifeq ($(FARE_SESSION_IMPACT),1)
	python3 scripts/measure-unit-impact.py
else
	python3 -m unittest -v test_fare
endif

integration:
	python3 -m unittest -v test_cli
