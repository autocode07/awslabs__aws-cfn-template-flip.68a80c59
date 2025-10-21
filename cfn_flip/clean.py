"""                                                                                                      
Copyright 2016-2017 Amazon.com, Inc. or its affiliates. All Rights Reserved.                                  
                                                                                                         
Licensed under the Apache License, Version 2.0 (the "License"). You may not use this file except in compliance with the License. A copy of the License is located at                                              
                                                                                                         
    http://aws.amazon.com/apache2.0/                                                                     
                                                                                                         
or in the "license" file accompanying this file. This file is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the License for the specific language governing permissions and limitations under the License.                                                 
"""

import json

def convert_join(sep, parts):
    """
    Fix a Join ;)
    """
    # If parts is empty, return empty string
    if not parts:
        return {"Fn::Sub": ""}
    
    # If there's only one part and it's a string, return it directly
    if len(parts) == 1 and isinstance(parts[0], str):
        return {"Fn::Sub": parts[0]}
    
    template_parts = []
    variables = {}
    
    for i, part in enumerate(parts):
        if isinstance(part, str):
            # For string literals, include them directly in the template
            template_parts.append(part)
        else:
            # For references/functions, create a variable placeholder
            var_name = f"var{i}"
            template_parts.append(f"${{{var_name}}}")
            variables[var_name] = part
    
    template = sep.join(template_parts)
    
    if variables:
        return {"Fn::Sub": [template, variables]}
    else:
        return {"Fn::Sub": template}

def clean(source):
    """
    Clean up the source:
    * Replace use of Fn::Join with Fn::Sub
    """

    if isinstance(source, dict):
        for key, value in source.items():
            if key == "Fn::Join":
                return convert_join(value[0], value[1])
            else:
                source[key] = clean(value)

    elif isinstance(source, list):
        return [clean(item) for item in source]

    return source
