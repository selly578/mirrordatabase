def filter_query(filters: dict,model,query_string):
    filters_list = {}
    for field,value in query_string.items():        
        if field.endswith("_from"):
            filters_list[f"{field.removesuffix("_from")}__gte"] = value 
        elif field.endswith("_to"):
            filters_list[f"{field.removesuffix("_to")}__lte"] = value 
        else:
            filters_list[f"{field}__{filters[field]}"] = value
    print(filters_list)
    return model.objects.filter(**filters_list)
