select 1 as mismatch
where (select coalesce(sum(amount),0) from {{ ref('fct_orders') }})
   <> (select coalesce(sum(total_sales),0) from {{ ref('customer_sales') }})
