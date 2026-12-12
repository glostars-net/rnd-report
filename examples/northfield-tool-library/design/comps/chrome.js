// Shared chrome for the Northfield Tool Library comps (worked example, invented content).
// Writes the icon and illustration sprite, the public header and the public footer into each page,
// so the five comps share one source. Works from file:// (no fetch).

const I = "fill='none' stroke='currentColor' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'";
const ink = "#17201c", pine = "#1f5a43", tag = "#f3c74b", steel = "#9aa59f", pale = "#dfe3dd";
const S = `stroke='${ink}' stroke-width='3' stroke-linejoin='round' stroke-linecap='round'`;

const icons = {
  search: `<circle cx='11' cy='11' r='7'/><path d='m20 20-4-4'/>`,
  menu: `<path d='M4 7h16M4 12h16M4 17h16'/>`,
  back: `<path d='M19 12H5m6-6-6 6 6 6'/>`,
  left: `<path d='m15 6-6 6 6 6'/>`,
  right: `<path d='m9 6 6 6-6 6'/>`,
  x: `<path d='M6 6l12 12M18 6 6 18'/>`,
  check: `<path d='m5 12.5 4.5 4.5L19 7.5'/>`,
  info: `<circle cx='12' cy='12' r='9'/><path d='M12 11v6M12 7.5v.5'/>`,
  cal: `<rect x='3.5' y='5' width='17' height='15' rx='2'/><path d='M3.5 10h17M8 3v4M16 3v4'/>`,
  clock: `<circle cx='12' cy='12' r='9'/><path d='M12 7v5l3 2'/>`,
  pin: `<path d='M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21z'/><circle cx='12' cy='9.5' r='2.5'/>`,
  scan: `<path d='M4 8V5h3M17 5h3v3M20 16v3h-3M7 19H4v-3M8 9v6M11 9v6M14 9v6M17 9v6'/>`,
  wifioff: `<path d='M3 3l18 18M8.5 16.5a5 5 0 0 1 7 0M5 12.6a10 10 0 0 1 5-2.5M14.5 10.2a10 10 0 0 1 4.5 2.4M2 9a15 15 0 0 1 4.5-2.8M10.5 5.1A15 15 0 0 1 22 9'/><circle cx='12' cy='20' r='.6'/>`,
  out: `<path d='M14 4h6v6M20 4l-9 9M18 14v5a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V7a1 1 0 0 1 1-1h5'/>`,
  ret: `<path d='M9 14 4 9l5-5'/><path d='M4 9h10a6 6 0 0 1 0 12h-3'/>`,
  alert: `<path d='M12 3 2 20h20L12 3z'/><path d='M12 10v4M12 17v.5'/>`,
  wrench: `<path d='M14.7 6.3a4 4 0 0 0 5 5L21 13l-8 8-2-2 6.6-6.6a4 4 0 0 1-5-5L10.4 5.2 14.7 6.3z'/><path d='M3 21l7-7'/>`,
  users: `<circle cx='9' cy='8' r='3.5'/><path d='M2.5 20a6.5 6.5 0 0 1 13 0'/><path d='M16 4.5a3.5 3.5 0 0 1 0 7M18 14a6.5 6.5 0 0 1 3.5 6'/>`,
  grid: `<rect x='4' y='4' width='7' height='7' rx='1'/><rect x='13' y='4' width='7' height='7' rx='1'/><rect x='4' y='13' width='7' height='7' rx='1'/><rect x='13' y='13' width='7' height='7' rx='1'/>`,
  chart: `<path d='M4 20V10M10 20V4M16 20v-7M22 20H2'/>`,
  gear: `<circle cx='12' cy='12' r='3'/><path d='M12 2v3M12 19v3M4.2 4.2l2.1 2.1M17.7 17.7l2.1 2.1M2 12h3M19 12h3M4.2 19.8l2.1-2.1M17.7 6.3l2.1-2.1'/>`,
  bell: `<path d='M6 16V11a6 6 0 0 1 12 0v5l2 2H4l2-2z'/><path d='M10 21h4'/>`,
  sms: `<path d='M4 5h16v11H9l-5 4V5z'/><path d='M8 10h8M8 13h5'/>`,
  card: `<rect x='3' y='5' width='18' height='14' rx='2'/><path d='M3 10h18M7 15h4'/>`,
  desk: `<path d='M3 10h18M5 10v10M19 10v10M8 6h8v4H8z'/>`,
  sync: `<path d='M20 12a8 8 0 0 1-14 5.3M4 12a8 8 0 0 1 14-5.3'/><path d='M18 3v4h-4M6 21v-4h4'/>`,
};

// Flat illustrations standing in for the library's own tool photographs (160 x 120).
const tools = {
  drill: `<rect x='38' y='28' width='76' height='30' rx='8' fill='${pine}' ${S}/><rect x='114' y='35' width='14' height='16' rx='2' fill='${steel}' ${S}/><path d='M128 43h20' ${S}/><path d='M62 58h24l-5 34H60z' fill='${pine}' ${S}/><rect x='48' y='92' width='48' height='15' rx='4' fill='${ink}' ${S}/><rect x='84' y='60' width='7' height='12' rx='2' fill='${tag}' ${S}/><path d='M50 38v10M58 38v10M66 38v10' stroke='${tag}' stroke-width='3' stroke-linecap='round'/>`,
  ladder: `<path d='M66 12h28' stroke='${ink}' stroke-width='10' stroke-linecap='round'/><path d='M68 16 44 108M92 16l24 92' stroke='${tag}' stroke-width='9' stroke-linecap='round'/><path d='M68 16 44 108M92 16l24 92' ${S} fill='none' stroke-width='2'/><path d='M63 36h34M57 58h46M51 80h58M47 98h66' ${S} stroke-width='4'/>`,
  saw: `<circle cx='76' cy='70' r='32' fill='${pale}' ${S}/><circle cx='76' cy='70' r='32' fill='none' stroke='${ink}' stroke-width='5' stroke-dasharray='3 5'/><circle cx='76' cy='70' r='6' fill='${ink}'/><path d='M40 66a36 36 0 0 1 72 0z' fill='${pine}' ${S}/><path d='M98 34c14-8 30-2 34 12l-20 10' fill='none' ${S} stroke-width='6'/><rect x='26' y='98' width='104' height='8' rx='2' fill='${steel}' ${S}/><rect x='104' y='40' width='8' height='12' rx='2' fill='${tag}' ${S}/>`,
  washer: `<rect x='34' y='40' width='56' height='54' rx='8' fill='${pine}' ${S}/><circle cx='44' cy='100' r='10' fill='${ink}'/><circle cx='82' cy='100' r='10' fill='${ink}'/><path d='M38 40V14h26' fill='none' ${S} stroke-width='5'/><rect x='44' y='52' width='36' height='10' rx='3' fill='${tag}' ${S}/><path d='M90 70c30 0 22-40 40-44' fill='none' ${S}/><path d='M124 30l26-16' ${S} stroke-width='5'/><rect x='118' y='26' width='12' height='16' rx='3' fill='${tag}' ${S}/>`,
  hedge: `<rect x='70' y='54' width='80' height='12' rx='2' fill='${steel}' ${S}/><path d='M74 54l4-6 4 6 4-6 4 6 4-6 4 6 4-6 4 6 4-6 4 6 4-6 4 6 4-6 4 6 4-6 4 6M74 66l4 6 4-6 4 6 4-6 4 6 4-6 4 6 4-6 4 6 4-6 4 6 4-6 4 6 4-6 4 6 4-6' fill='none' stroke='${ink}' stroke-width='2.5' stroke-linejoin='round'/><rect x='20' y='46' width='54' height='28' rx='10' fill='${pine}' ${S}/><path d='M34 46c0-18 30-18 30 0' fill='none' ${S} stroke-width='6'/><path d='M14 60h8' ${S} stroke-width='6'/><rect x='40' y='54' width='14' height='6' rx='2' fill='${tag}'/>`,
  barrow: `<path d='M30 42h92l-18 36H46z' fill='${pine}' ${S}/><circle cx='118' cy='92' r='15' fill='${ink}'/><circle cx='118' cy='92' r='5' fill='${steel}'/><path d='M46 78l72 14M12 58l34 20' fill='none' ${S} stroke-width='5'/><path d='M56 80l-6 26M86 80l2 22' ${S} stroke-width='5'/><path d='M38 50h76' stroke='${tag}' stroke-width='4' stroke-linecap='round'/>`,
  sander: `<ellipse cx='72' cy='96' rx='46' ry='10' fill='${ink}'/><path d='M34 92c0-34 18-52 38-52s38 18 38 52z' fill='${pine}' ${S}/><path d='M58 40c4-14 24-14 28 0' fill='none' ${S} stroke-width='6'/><path d='M110 76h18' ${S} stroke-width='6'/><rect x='124' y='62' width='26' height='30' rx='8' fill='${tag}' ${S}/><circle cx='72' cy='68' r='6' fill='${tag}' ${S}/>`,
  tile: `<rect x='14' y='84' width='132' height='14' rx='3' fill='${pine}' ${S}/><path d='M22 70h116' ${S} stroke-width='5'/><path d='M30 70v14M130 70v14' ${S} stroke-width='4'/><rect x='70' y='60' width='22' height='16' rx='3' fill='${steel}' ${S}/><path d='M82 60 116 22' ${S} stroke-width='6'/><rect x='108' y='12' width='26' height='14' rx='5' fill='${tag}' ${S} transform='rotate(-48 121 19)'/><rect x='34' y='76' width='36' height='8' fill='${pale}' ${S} stroke-width='2'/>`,
  level: `<rect x='10' y='48' width='140' height='24' rx='4' fill='${tag}' ${S}/><rect x='66' y='53' width='28' height='14' rx='7' fill='#cfe9d9' ${S} stroke-width='2.5'/><path d='M80 53v14' stroke='${ink}' stroke-width='2'/><circle cx='78' cy='60' r='3.5' fill='#fff'/><circle cx='28' cy='60' r='6' fill='${pale}' ${S} stroke-width='2.5'/><circle cx='132' cy='60' r='6' fill='${pale}' ${S} stroke-width='2.5'/><path d='M44 48v8M54 48v5M106 48v5M116 48v8' stroke='${ink}' stroke-width='2'/>`,
  sockets: `<rect x='18' y='26' width='124' height='76' rx='8' fill='${pine}' ${S}/><rect x='28' y='38' width='104' height='54' rx='4' fill='${ink}'/><g fill='${steel}' stroke='${ink}' stroke-width='2'><circle cx='42' cy='56' r='6'/><circle cx='58' cy='56' r='7'/><circle cx='76' cy='56' r='8'/><circle cx='96' cy='56' r='9'/><circle cx='118' cy='56' r='10'/></g><rect x='34' y='74' width='60' height='10' rx='5' fill='${tag}' ${S} stroke-width='2'/><circle cx='112' cy='80' r='6' fill='${tag}' ${S} stroke-width='2'/>`,
  carpet: `<path d='M74 10h22' ${S} stroke-width='7'/><path d='M86 12v26' ${S} stroke-width='5'/><rect x='62' y='36' width='44' height='52' rx='10' fill='${pine}' ${S}/><rect x='70' y='44' width='28' height='18' rx='4' fill='#cfe9d9' ${S} stroke-width='2.5'/><path d='M50 88h70v12H50z' fill='${ink}' ${S}/><circle cx='62' cy='106' r='5' fill='${steel}' ${S} stroke-width='2'/><circle cx='108' cy='106' r='5' fill='${steel}' ${S} stroke-width='2'/><rect x='72' y='68' width='24' height='8' rx='3' fill='${tag}'/>`,
  stud: `<rect x='52' y='18' width='56' height='86' rx='16' fill='${tag}' ${S}/><rect x='62' y='30' width='36' height='22' rx='4' fill='${ink}'/><path d='M68 44h8M80 38v12M86 44h6' stroke='#7fd1a3' stroke-width='2.5' stroke-linecap='round'/><circle cx='80' cy='72' r='8' fill='${pine}' ${S} stroke-width='2.5'/><path d='M62 92h36' stroke='${ink}' stroke-width='2.5' stroke-linecap='round'/>`,
};

const logo = `<symbol id='logo' viewBox='0 0 40 40'><path d='M10 4h24v32H10L4 20z' fill='${tag}'/><circle cx='12.5' cy='20' r='3' fill='${pine}'/><path d='M19 13v14M19 13l9 14M28 13v14' fill='none' stroke='${ink}' stroke-width='3' stroke-linecap='round' stroke-linejoin='round'/></symbol>`;

const sprite =
  `<svg xmlns='http://www.w3.org/2000/svg' style='display:none'>` +
  logo +
  Object.entries(icons).map(([k, v]) => `<symbol id='i-${k}' viewBox='0 0 24 24' ${I}>${v}</symbol>`).join("") +
  Object.entries(tools).map(([k, v]) => `<symbol id='t-${k}' viewBox='0 0 160 120'>${v}</symbol>`).join("") +
  `</svg>`;

document.body.insertAdjacentHTML("afterbegin", sprite);

const brand = (cls = "") =>
  `<a class='brand ${cls}' href='home.html'><svg aria-hidden='true'><use href='#logo'/></svg><b>Northfield<small>Tool Library</small></b></a>`;

const header = (current) => {
  const nav = [["catalogue.html", "Catalogue"], ["#how", "How borrowing works"], ["#join", "Membership"], ["#visit", "Visit"]];
  return `<header class='site-head'><div class='wrap'>${brand()}
  <nav class='site-nav' aria-label='Main'>${nav.map(([h, t]) => `<a href='${h}'${t === current ? " aria-current='page'" : ""}>${t}</a>`).join("")}</nav>
  <div class='head-actions'><a class='signin' href='#signin'>Sign in</a><a class='btn tagged' href='#join'>Join</a>
  <button class='menu-btn' aria-label='Menu'><svg><use href='#i-menu'/></svg></button></div></div></header>`;
};

const footer = `<footer class='site-foot'><div class='wrap'>
  <div>${brand()}<p style='margin-top:14px;max-width:30ch'>A volunteer-run lending library for tools, in the garage behind the community center.</p></div>
  <div><h3>Open</h3><ul><li>Thursday 5 to 8 pm</li><li>Saturday 9 am to 1 pm</li><li>Sunday noon to 3 pm</li></ul></div>
  <div><h3>Borrowing</h3><ul><li><a href='catalogue.html'>Catalogue</a></li><li><a href='#how'>How it works</a></li><li><a href='#rules'>Borrowing agreement</a></li><li><a href='#repair'>Report a problem</a></li></ul></div>
  <div><h3>Get involved</h3><ul><li><a href='#join'>Become a member</a></li><li><a href='#volunteer'>Volunteer at the desk</a></li><li><a href='#donate'>Donate a tool</a></li></ul></div>
  <p class='fine'>Design study for a proposal. Sample content: names, tools and dates are invented.</p>
</div></footer>`;

for (const el of document.querySelectorAll("[data-chrome='site-head']")) el.outerHTML = header(el.dataset.current || "");
for (const el of document.querySelectorAll("[data-chrome='site-foot']")) el.outerHTML = footer;
for (const el of document.querySelectorAll("[data-chrome='brand']")) el.outerHTML = brand();
