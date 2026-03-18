.PHONY: create-practice remove-practice

create-practice:
indef NAME
	$(error NAME is not defined)
endif
	mkdir -p $(NAME)


remove-practice:
indef NAME
	$(error NAME is not defined)
endif
	rm -rf $(NAME)
