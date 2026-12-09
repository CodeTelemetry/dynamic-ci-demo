.PHONY: unit integration
unit:
	python3 -m unittest -v test_fare

integration:
	python3 -m unittest -v test_cli
