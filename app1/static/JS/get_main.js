async function get(no_post)
{
    return await fetch('/main_res?no='+no_post,{method:'GET'}).then(response => response.json());
}
async function get_prd(id)
{
    return await fetch('/ret_prd?id='+id, {method:'GET'}).then(response => response.json());
}