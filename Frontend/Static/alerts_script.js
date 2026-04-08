async function loadData() {
    const res = await fetch("/events");
    const data = await res.json();

    let html = ""
    data.slice().reverse().forEach(item => {
        html +=
            `
        <div class="card">
            <img src="${item.image}"/>
            <video controls width="100%">
                <source src="${item.video}" type="video/mp4">
            </video>
            <div class="card_content">
                <h3>${item.event}</h3>
                <p>${item.track_id}</p>
                <p>${item.time}</p>
                </div>
        </div>
        `;
    });
    document.getElementById("alerts").innerHTML = html;
};
loadData();
setInterval(loadData, 5000);