var data = {};

async function set_data(rdata)
{
  data = rdata;
  console.log("JS",data);
}



async function carousel_ani(mode) {
  // console.log("JS_2", data);
    const dur = 300;
    const left = document.getElementById("item_1");
    const center = document.getElementById("item_2");
    const right = document.getElementById("item_3");
    const item_list = [left, center, right];
    const class_list = [];
    for (let i of item_list)
    {
        class_list.push(Number(i.className.split(" ")[1]));
    }
    if(mode=='left')
    {function say()
    {
        // console.log(class_list, test);

        for (let i = 0; i<3; i++)
        {   
            // console.log(data[class_list[i]+1]['id']);
            if (class_list[i]+1 > Object.keys(data).length)
            {
                item_list[i].querySelector("img").src = "/static/products/" + data[1]["name"] + "/" + data[1]["image"][0];
                item_list[i].querySelector('.name').innerHTML = data[1]["title"];
                item_list[i].onclick = ()=>{prd_click(data[1]['id'])};
            }
            else
            {
              item_list[i].querySelector("img").src = "/static/products/" + data[class_list[i]+1]["name"] + "/" + data[class_list[i]+1]["image"][0];
              item_list[i].querySelector('.name').innerHTML = data[class_list[i]+1]["title"];
              item_list[i].onclick = ()=>{prd_click(data[class_list[i]+1]['id'])};
            }
            if (class_list[i]+1>Object.keys(data).length)
            {
                item_list[i].className = ("item "+ String(1));
            }
            else
            {
                item_list[i].className = ("item "+ String(class_list[i]+1));
            }
        }
        right.animate(
          [
            {transform: 'scale(0)', filter: 'blur(20px)'},
            {transform:'scale(1)'}
          ],
          {
            duration: 100,
            iterations: 1,
            easing: "ease-out"
          }
        );
    }
    left.animate(
      [
        {},
        { transform: "translateX(-100%) scale(0)", opacity:"0"},
      ],
      {
        duration: dur,
        iterations: 1,
        easing: "ease-out",
      }

    ).addEventListener("finish", ()=>{say();});
    center.animate(
      [
        {},
        { transform: "translateX(-133%)"},
      ],
      {
        duration: dur,
        iterations: 1,
        easing: "ease-out",
      }
    );
    right.animate(
      [
        {},
        { transform: "translateX(-133%)"},
      ],
      {
        duration: dur,
        iterations: 1,
        easing: "ease-out",
      }
    );
}
else
{function say_r()
    {
        // console.log(class_list, test);
        for (let i = 0; i<3; i++)
        {
            if (class_list[i]-1 ==0)
            {
                item_list[i].querySelector("img").src = "/static/products/" + data[Object.keys(data).length]["name"] + "/" + data[Object.keys(data).length]["image"][0];
                item_list[i].querySelector('.name').innerHTML = data[Object.keys(data).length]["title"];
                item_list[i].onclick = ()=>{prd_click(data[Object.keys(data).length]['id'])};

            }
            else
            {
              item_list[i].querySelector("img").src = "/static/products/" + data[class_list[i]-1]["name"] + "/" + data[class_list[i]-1]["image"][0];
              item_list[i].querySelector('.name').innerHTML = data[class_list[i]-1]["title"];
              item_list[i].onclick = ()=>{prd_click(data[class_list[i]-1]['id'])};

            }
            if (class_list[i]-1==0)
            {
                item_list[i].className = ("item "+ String(Object.keys(data).length));
            }
            else
            {
                item_list[i].className = ("item "+ String(class_list[i]-1));
            }

        }
        left.animate(
          [
            {transform: 'scale(0)', filter: 'blur(20px)'},
            {transform:'scale(1)'}
          ],
          {
            duration: 100,
            iterations: 1,
            easing: "ease-out"
          }
        );
    }
    left.animate(
      [
        {},
        { transform: "translateX(133%)"},
      ],
      {
        duration: dur,
        iterations: 1,
        easing: "ease-out",
      }

    ).addEventListener("finish", ()=>{say_r();});
    center.animate(
      [
        {},
        { transform: "translateX(133%)"},
      ],
      {
        duration: dur,
        iterations: 1,
        easing: "ease-out",
      }
    );
    right.animate(
      [
        {},
        { transform: "translateX(100%) scale(0)", opacity: "0"},
      ],
      {
        duration: dur,
        iterations: 1,
        easing: "ease-out",
      }
    );

}

  }
  