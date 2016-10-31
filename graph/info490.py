''' 
@begin Dictionary_Operation @desc Do construction, addition, removal operations to the dictionary
@in keys @in values @in new_dict @in many_dict
@out updated_dictionary
'''

def dict_from_lists(keys, values):
    '''
    @begin construct_dict 
    @desc Constructs a dictionary
    @in keys @in values
    @out dictionary
    Constructs a dictionary using the first input list as keys and second as values.
    
    Parameters
    __________
    keys: A list.
    values: A list.
    
    Returns
    _______
    output: A dictionary.
    '''
    return dict(zip(keys, values))
    '''
    @end construct_dict
    '''

def add_one(d, to_add):
    '''
    @begin add_one
    @desc Adds the second dictionary to the first dictionary
    @in dictionary
    @in new_dict
    @out updated_dictionary
    Adds the second dictionary to the first dictionary.
    
    Parameters
    __________
    d: A dictionary.
    to_add: A dictionary that will be added to d.
    
    Returns
    _______
    output: The updated dictionary d. 
    '''
    if not to_add:
        return d
    for secondKey in list(to_add.keys()):
        d[secondKey] = to_add[secondKey]
    return d
    '''
    @end add_one
    '''
    
def add_many(d, *dicts_to_add):
    '''
    @begin add_many
    @desc Adds many dictionaries to the first dictionary.
    @in dictionary
    @in many_dict
    @out updated_dictionary
    Adds many dictionaries to the first dictionary.
    
    Parameters
    __________
    d: A dictionary.
    *dicts_to_add: Arbitrary number of dictionaries (1 or more dictionaries) that will be added to d.
    
    Returns
    _______
    output: The updated dictionary d. 
    '''
    rtn = d
    for i in range(0,len(dicts_to_add)):
        rtn = add_one(d, dicts_to_add[i])
        
    return rtn
    '''
    @end add_many
    '''
    
def remove(d, to_remove):
    '''
    @begin remove
    @desc Removes the second dictionary from the first dictionary.
    @in dictionary
    @in new_dict
    @out updated_dictionary
    Removes the second dictionary from the first dictionary. 
    
    Parameters
    __________
    d: A dicionary.
    to_remove: A dictionary that will be removed from d. 
    
    Returns
    _______
    output: The updated dictionary d. 
    '''
    for i,j in to_remove.items():
        if i in d and d[i]==j:
            del d[i]
            
    return d
    '''
    @end remove
    '''
    
# lists
names = ["Eevee", "Vaporeon", "Jolteon", "Flareon", "Pikachu"]
types = ["Normal", "Water", "Electric", "Fire", "Electric"]

# dictionaries
generationII = {"Espeon": "Psychic", "Umbreon": "Dark"}
generationIV = {"Leafeon": "Grass", "Glaceon": "Ice"}
generationVI = {"Sylveon": "Fairy"}

eeveelution = dict_from_lists(names,types)
add_many(eeveelution, generationII,generationIV,generationVI)
remove(eeveelution, {"Pikachu": "Electric"})

'''
@end Dictionary_Operation
'''
