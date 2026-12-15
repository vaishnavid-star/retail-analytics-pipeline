with ranked as (
    select *, row_number() over (
        partition by order_id order by version desc
    ) as rn
    from {{ source('bronze', 'order_events') }}
)
select order_id, customer_id, amount, version
from ranked
where rn = 1 and not is_deleted
