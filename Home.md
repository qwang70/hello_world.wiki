# A Tutorial to Visualize your Python Script Workflow With YesWorkflow

Hi Everyone,

Did you ever find lost when you're writing code with Python and don't know why you're writing this piece of function?  I do. As your fellow student, I always forget my final goal to achieve of the homework when I'm focusing on debugging the subproblems. Why we're formatting the data of the airport? Oh! That's because we want to find the northmost and southmost airports! Why we're combining film info and user ranking? Oh! That's because we want to find the comedy show with highest rank! As you can see, it is very easy to get lost when solving the subproblems. 

Then here comes the question: is there an easy way to understand our final goal, as well as intermediate recipes to achieve the goal? YesWorkflow might do the trick. It could document your code, and visualize your code as a workflow graph, so that you can understand your task just at a glance.

## YesWorkflow 

YesWorkflow(YW) is a scientific workflow management system that captures prospective provenance. YesWorkflow is language independent, meaning it can be used in any programming language. In this tutorial, we will use Python, because this course mainly focuses on Python. Users only need to mark their codes with simple YesWorkflow annotation, and YW will generate a workflow graph for the script. The Github page of YesWorkflow is over [here](https://github.com/yesworkflow-org/yw-prototypes/tree/master). It contains details for installation and usage. Now There's also an online version for YesWorkflow. We will use this [YesWorkflow Editor](try.yesworkflow.org) in our tutorial.

## Example: Dictionary Operation in Homework 4 Problem 3

Remember in Week 4, we learnt how to construct, add and remove dictionaries in Python. We will create a workflow graph that shows what parameters are used and how these function are related with parameters.

### What can we get out of YesWorkflow graph

![wholegraph](https://raw.githubusercontent.com/wiki/qwang70/hello_world/graph/combine.png)

In this YesWorkflow Graph, yellow box represents data, and green box represents computational steps (in our case, it represents every function). We can clearly see the inputs and outputs of every function. For example, we can use keys and values to construct a dictionary. We can add/remove a second dictionary from the first dictionary by using an existing dictionary and a new dictionary as input, and it would generate an updated dictionary, etc.

By using this kind of workflow graph, we can easy understand and functionality of the whole workflow by reading the title, and more importantly, we can know what's the global inputs and outputs by looking at arrows pointing towards/outwards the board, the intermediate data products(yellow box), and computational steps to produce each data product. Instead of thinking functions as separate parts of the homework, we combine them into a whole picture, and reveals how these computational steps are connected by this workflow graph.

### How to generate the visualization

1. set up

    1.open YesWorkflow Editor 
 
    ```
    # the following address into your browser:
    try.yesworkflow.org
    ```

    ![yw1 graph](https://raw.githubusercontent.com/wiki/qwang70/hello_world/graph/yw1.png)

    2. paste all your python code from Dictionary Operation problem into the left part of YesWorkflow Editor (Your code need not to be the same as mine)

    ![yw2 graph](https://raw.githubusercontent.com/wiki/qwang70/hello_world/graph/yw2.png)

2. Declare the workflow

    We will learn how to add our first YesWorkflow annotation in this section. YW annotation should be put inside comment. In python, it should be put either after `#`, or between a pair of `'''` or `"""`. All YesWorkflow annotation tags start with `@`. We will first introduce `@BEGIN` and `@END`.

    **`@BEGIN` and `@END`**:

    As the name says, `@BEGIN Name` and `@END Name` define the beginning of a workflow or block and the end of a workflow or block. All the code between `@BEGIN` and `@END` are regarded as the intermediate steps of the workflow. In our case, we can name our workflow as "Dictionary_Operation", so we can put the `@BEGIN Dictionary_Operation` before the first line of the code, and `@END Dictionary_Operation` after the last line of the code.


    **`@DESC`**: User can put a simple description for the function. For example:
    ```Python
    # @DESC Do construction, addition, removal operations to the dictionary
    ```

    Let's define our workflow by marking our script with `@BEGIN`, `@END` and `@DESC`.
        
    ```Python 
    '''
    @begin Dictionary_Operation @desc Do construction, addition, removal operations to the dictionary
    '''
    # This is the first line of the actual code
    def dict_from_lists(keys, values):
    
    ...
    ...
    ...

    eeveelution = dict_from_lists(names,types)
    add_many(eeveelution, generationII,generationIV,generationVI)
    remove(eeveelution, {"Pikachu": "Electric"})

    # This is the last line of the actual code

    '''
    @end Dictionary_Operation
    '''

    ```

    ![first](https://raw.githubusercontent.com/wiki/qwang70/hello_world/graph/firstBlock.png)

    You can then see from the right side of the page, a simple workflow box shows up. Now from the graph, we know what's the goal of the python script on the left side, but we would like to know some more internal steps of the script. We'll add some details in our next step. 

3. Mark the functions

    A good thing about using YesWorkflow to create prospective workflow graph is that it won't try to run the code. This mean YesWorkflow allows code to be incomplete. So as long as the user know the functionality, inputs and outputs of a function, the user can create the graph. 

    We will also mark every function with `@BEGIN`, `@END` and `@DESC`tags as we did in the previous section. This time, we put `@BEGIN` and `@DESC` and the beginning of  the function, and `@END` at the end of the function.

    **`@in` and `@out`**: These two tags denotes the input data and output data of a block/function.

    Let's take function `dict_from_lists` as an example. Since the function is already well documented, it is very simple to make YesWorkflow comment from it.

    ```Python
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
    ```
    We name this block as `construct_dict`; it takes two inputs `@in keys @in values`, and one output `@out dictionary`. This exactly corresponds to our documentation.

4. Update the global inputs and outputs.

    One important thing that we should remember is that, after we mark a function, if any of the input  or output is a global variable, we should add another tag `@in` or `@out` after the workflow declaration. In our case, the workflow is `Dictionary_Operation`.

    ```Python
    ''' 
    @begin Dictionary_Operation @desc Do construction, addition, removal operations to the dictionary
    @in keys @in values
    '''
    # This is the first line of the actual code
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

    ...
    ...
    ...

    eeveelution = dict_from_lists(names,types)
    add_many(eeveelution, generationII,generationIV,generationVI)
    remove(eeveelution, {"Pikachu": "Electric"})

    # This is the last line of the actual code

    '''
    @end Dictionary_Operation
    '''

    ```

    Then you should be able to see the updated workflow graph on the rightside of the webpage. 

    ![second](https://raw.githubusercontent.com/wiki/qwang70/hello_world/graph/secondBlock.png)

5. Repeat step 3 and 4 and mark all your functions and internal steps. A complete YesWorkflow annotatd Python script can be found over [here](https://raw.githubusercontent.com/wiki/qwang70/hello_world/graph/info490.py). If you click "Across" mode at the right bottom corner, YesWorkflow would generate the following workflow graph:

    ![wholegraph](https://raw.githubusercontent.com/wiki/qwang70/hello_world/graph/combine.png)
    
6. Unfortunately, there's no save image option yet on this site. If you have Graphviz installed on your computer, you can save the image into any format by first saving the dot file to your local computer and run the following command to generate graph figure. Please check out [YesWorkflow Github page](https://github.com/yesworkflow-org/yw-prototypes/tree/master) for more detail information.


    ```
    # generate pdf and png files
    dot -Tpdf Dictionary_Operation.gv -o Dictionary_Operation.pdf
    dot -Tpng Dictionary_Operation.gv -o Dictionary_Operation.png
    ```

    ![save](https://raw.githubusercontent.com/wiki/qwang70/hello_world/graph/save.png)

If you have any question regarding this tutorial, please contact Qiwen Wang(qwang70@illinois.edu).
