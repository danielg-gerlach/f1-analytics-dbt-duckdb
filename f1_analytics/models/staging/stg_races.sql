select 
    -- IDs
    raceid as race_id, 
    circuitid as circuit_id, 

    -- Race details
    name as race_name, 
    year as race_year, 
    round, 

    -- Timestamps
    cast(date as date) as race_date,
    time as race_time,

    -- Misc
    url

from {{ source('raw_f1', 'races') }}