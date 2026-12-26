import json

def get_admin_html(user_count, admin_secret, users_table_html, bookings_list, user_name_map):
    try:
        bookings_json = json.dumps(bookings_list or [], ensure_ascii=False)
    except Exception:
        bookings_json = "[]"
    
    try:
        user_names_json = json.dumps(user_name_map or [], ensure_ascii=False)
    except Exception:
        user_names_json = "{}"

    template = """<!DOCTYPE html>
<html>
<head>
    <meta charset="utf-8">
    <title>Lenner Műhely Admin Panel</title>
    <style>
        body { font-family: Arial; background: #121212; color: #fff; padding: 20px; margin: 0; }
        .header-container { display: flex; justify-content: space-between; align-items: center; margin-bottom: 20px; }
        h1, h2 { color: #FF8C00; margin: 0; }
        
        table { border-collapse: collapse; width: 100%; margin-bottom: 20px; background: #1E1E1E; }
        th, td { border: 1px solid #444; padding: 10px; text-align: left; vertical-align: middle; }
        th { background: #222; }
        
        .card { background: #1E1E1E; padding: 25px; border-radius: 12px; margin-bottom: 25px; box-sizing: border-box; width: 100%; }
        input, button { padding: 8px; margin: 4px 0; background: #222; color: #fff; border: 1px solid #FF8C00; border-radius: 4px; }
        button { background: #FF8C00; color: #000; font-weight: bold; cursor: pointer; }
        
        .btn-delete { background: #C0392B; color: #fff; border: none; padding: 5px 10px; border-radius: 4px; cursor: pointer; font-weight: bold; }
        .btn-delete:hover { background: #E74C3C; }

        .btn-clear-chat { background: #C0392B; color: #fff; border: none; padding: 5px 10px; border-radius: 4px; cursor: pointer; font-weight: bold; margin-left: 5px; }
        .btn-clear-chat:hover { background: #E74C3C; }

        .btn-log { background: #FF8C00; color: #000; border: none; padding: 6px 12px; border-radius: 4px; font-weight: bold; cursor: pointer; margin-left: 8px; }
        .btn-log:hover { background: #FFA500; }

        .btn-title-tab { background: #FF8C00; color: #000; border: none; padding: 6px 12px; border-radius: 4px; font-weight: bold; cursor: pointer; margin-left: 6px; }
        .btn-title-tab:hover { background: #FFA500; }

        .btn-invoice-tab { background: #27AE60; color: #fff; border: none; padding: 5px 10px; border-radius: 4px; font-weight: bold; cursor: pointer; }
        .btn-invoice-tab:hover { background: #2ECC71; }

        .btn-chat-open { background: #27AE60; color: #fff; border: none; padding: 5px 10px; border-radius: 4px; font-weight: bold; cursor: pointer; margin-right: 5px; animation: pulse-green 2s infinite; }
        .btn-chat-open:hover { background: #2ECC71; }

        @keyframes pulse-green {
            0% { box-shadow: 0 0 0 0 rgba(39, 174, 96, 0.7); }
            70% { box-shadow: 0 0 0 8px rgba(39, 174, 96, 0); }
            100% { box-shadow: 0 0 0 0 rgba(39, 174, 96, 0); }
        }

        .sound-toggle-btn { background: #222; color: #FF8C00; border: 1px solid #FF8C00; padding: 8px 15px; font-weight: bold; border-radius: 6px; cursor: pointer; }

        .user-row-wrapper {
            position: relative;
            display: flex;
            align-items: center;
        }
        .status-dot {
            position: absolute;
            left: -22px;
            width: 12px;
            height: 12px;
            border-radius: 50%;
        }
        .status-online { background-color: #2ECC71; box-shadow: 0 0 8px #2ECC71; }
        .status-offline { background-color: #E74C3C; }

        .data-panel, .invoice-panel {
            display: none;
            background: #181818;
            border: 1px solid #FF8C00;
            padding: 10px;
            margin-top: 8px;
            border-radius: 6px;
            color: #ddd;
            font-size: 14px;
        }
        .invoice-panel {
            border-color: #27AE60;
        }

        #log-sidebar {
            position: fixed; top: 20px; right: 20px; width: 440px; height: calc(100vh - 100px);
            background: #1A1A1A; border: 2px solid #FF8C00; border-radius: 10px; display: none;
            flex-direction: column; box-shadow: 0 5px 25px rgba(0,0,0,0.8); z-index: 999;
        }
        #log-header {
            background: #222; padding: 12px 15px; color: #FF8C00; font-weight: bold;
            display: flex; justify-content: space-between; align-items: center;
            border-top-left-radius: 8px; border-top-right-radius: 8px;
        }
        .log-header-buttons { display: flex; gap: 6px; align-items: center; }
        #log-body { flex: 1; padding: 15px; overflow-y: auto; display: flex; flex-direction: column; gap: 10px; }

        #bubbles-container {
            position: fixed; bottom: 20px; right: 20px; display: flex; flex-direction: row-reverse; gap: 10px; z-index: 1000;
        }
        .user-bubble {
            width: 180px; height: 45px; background: #D35400; color: #fff; border-radius: 8px;
            display: flex; align-items: center; justify-content: center; font-weight: bold;
            cursor: pointer; box-shadow: 0 4px 10px rgba(0,0,0,0.5); text-align: center; font-size: 13px; padding: 5px; box-sizing: border-box;
        }
        .blinking { animation: blink 1s infinite; }
        @keyframes blink { 0% { opacity: 1; } 50% { opacity: 0.3; } 100% { opacity: 1; } }

        #chat-modal {
            position: fixed; bottom: 75px; right: 20px; width: 450px; height: 480px;
            background: #1E1E1E; border: 2px solid #FF8C00; border-radius: 10px; display: none;
            flex-direction: column; box-shadow: 0 5px 15px rgba(0,0,0,0.7); z-index: 1001;
        }
        #chat-header {
            background: #222; padding: 10px 15px; color: #FF8C00; font-weight: bold;
            display: flex; justify-content: space-between; align-items: center; border-top-left-radius: 8px; border-top-right-radius: 8px;
        }
        #chat-body { flex: 1; padding: 15px; overflow-y: auto; display: flex; flex-direction: column; gap: 10px; }
        .message-bubble { padding: 8px 12px; border-radius: 8px; max-width: 80%; font-size: 14px; word-break: break-word; }
        .msg-user { background: #333; color: #fff; }
        .msg-admin { background: #FF8C00; color: #000; font-weight: bold; }
        #chat-footer { padding: 10px; background: #222; display: flex; gap: 5px; }
        #chat-footer input { flex: 1; }
    </style>
    <script>
        let allBookings = __BOOKINGS_JSON__;
        let userNames = __USER_NAMES_JSON__;
        let currentMonthIdx = 0;
        const monthNames = ["Január", "Február", "Március", "Április", "Május", "Június", "Július", "Augusztus", "Szeptember", "Október", "November", "December"];
        const dayHeaders = ["H", "K", "Sze", "Cs", "P", "Szo", "V"];

        let currentChatUser = "";
        let currentLogUser = "";
        let isChatOpen = false;
        let soundEnabled = true;

        function getStorage(key) {
            try { return JSON.parse(localStorage.getItem(key)) || {}; } catch(e) { return {}; }
        }
        function setStorage(key, val) {
            try { localStorage.setItem(key, JSON.stringify(val)); } catch(e) {}
        }

        let userLastSeenCount = getStorage('userLastSeenCount');
        let persistentBubbles = getStorage('persistentBubbles');

        function playNotificationSound() {
            if (!soundEnabled) return;
            try {
                let AudioContext = window.AudioContext || window.webkitAudioContext;
                if (!AudioContext) return;
                let ctx = new AudioContext();
                let osc1 = ctx.createOscillator();
                let osc2 = ctx.createOscillator();
                let gain = ctx.createGain();
                osc1.type = 'sine'; osc2.type = 'sine';
                let now = ctx.currentTime;
                osc1.frequency.setValueAtTime(587.33, now);
                osc2.frequency.setValueAtTime(880, now + 0.12);
                gain.gain.setValueAtTime(0.15, now);
                gain.gain.exponentialRampToValueAtTime(0.01, now + 0.35);
                osc1.connect(gain); osc2.connect(gain); gain.connect(ctx.destination);
                osc1.start(now); osc1.stop(now + 0.12);
                osc2.start(now + 0.12); osc2.stop(now + 0.35);
            } catch(e) {}
        }

        function toggleSound() {
            soundEnabled = !soundEnabled;
            let btn = document.getElementById('sound-btn');
            if (soundEnabled) {
                btn.innerText = "🔊 Hang: BE";
                btn.style.borderColor = "#FF8C00";
                btn.style.color = "#FF8C00";
                playNotificationSound();
            } else {
                btn.innerText = "🔇 Hang: KI";
                btn.style.borderColor = "#777";
                btn.style.color = "#777";
            }
        }

        function toggleClientRegistry() {
            let card = document.getElementById('client-registry-card');
            if (card.style.display === 'none' || card.style.display === 'none !important' || card.style.display === '') {
                card.style.setProperty('display', 'block', 'important');
            } else {
                card.style.setProperty('display', 'none', 'important');
            }
        }

        function changeMonth(direction) {
            currentMonthIdx += direction;
            if (currentMonthIdx < 0) currentMonthIdx = 11;
            if (currentMonthIdx > 11) currentMonthIdx = 0;
            renderSingleMonthCalendar();
        }

        function renderSingleMonthCalendar() {
            document.getElementById('admin-month-title').innerText = "2027. " + monthNames[currentMonthIdx];
            let container = document.getElementById('admin-single-month-container');
            
            let year = 2027;
            let m = currentMonthIdx;
            let firstDay = new Date(year, m, 1).getDay();
            let firstDayIndex = (firstDay === 0) ? 6 : firstDay - 1;
            let daysInMonth = new Date(year, m + 1, 0).getDate();

            let html = '<div style="display: grid; grid-template-columns: repeat(7, 1fr); gap: 8px; text-align: center; font-weight: bold; font-size: 14px; margin-bottom: 10px;">';
            dayHeaders.forEach((d, idx) => {
                let color = idx >= 5 ? '#FF8C00' : '#aaa';
                html += '<div style="color: ' + color + ';">' + d + '</div>';
            });
            html += '</div>';

            html += '<div style="display: grid; grid-template-columns: repeat(7, 1fr); gap: 8px;">';
            for (let i = 0; i < firstDayIndex; i++) {
                html += '<div></div>';
            }
            for (let d = 1; d <= daysInMonth; d++) {
                let dateObj = new Date(year, m, d);
                let dayOfWeek = dateObj.getDay();
                let isWeekend = (dayOfWeek === 0 || dayOfWeek === 6);
                let bg = isWeekend ? 'transparent' : '#27AE60';
                let color = isWeekend ? '#555' : '#fff';
                let cursor = isWeekend ? 'default' : 'pointer';
                let dayStr = '2027. ' + monthNames[m] + ' ' + d + '.';

                if (isWeekend) {
                    html += '<div style="background: ' + bg + '; color: ' + color + '; height: 42px; display: flex; align-items: center; justify-content: center; border-radius: 8px; font-size: 16px; font-weight: bold;">' + d + '</div>';
                } else {
                    html += '<div onclick="openDayScheduleModal(\'' + dayStr + '\')" style="background: ' + bg + '; color: ' + color + '; height: 42px; display: flex; align-items: center; justify-content: center; border-radius: 8px; font-size: 16px; font-weight: bold; cursor: ' + cursor + '; transition: 0.2s;" onmouseover="this.style.opacity=\\'0.8\\'" onmouseout="this.style.opacity=\\'1\\'">' + d + '</div>';
                }
            }
            html += '</div>';
            container.innerHTML = html;
        }

        function openDayScheduleModal(dayStr) {
            let title = document.getElementById('side-schedule-title');
            let body = document.getElementById('side-schedule-body');
            title.innerText = "Napi Munkarend: " + dayStr;

            const hourlySlots = ["08:00", "09:00", "10:00", "11:00", "12:00", "13:00", "14:00", "15:00", "16:00"];
            let html = '';

            hourlySlots.forEach(hour => {
                let slotKey = dayStr + " " + hour;
                let booking = allBookings.find(b => b.slot === slotKey);
                
                html += '<div style="display: flex; justify-content: space-between; align-items: center; background: #121212; padding: 8px 12px; border-radius: 6px; border: 1px solid #333;">';
                html += '<span style="font-size: 14px; font-weight: bold; color: #fff;">' + hour + '</span>';

                if (booking) {
                    let isCompleted = (booking.status === "ELVÉGEZVE");
                    let statusBadge = isCompleted ? 
                        '<span style="background: rgba(39,174,96,0.2); color: #27AE60; padding: 2px 6px; border-radius: 4px; font-size: 10px; font-weight: bold;">🟢 ELVÉGEZVE</span>' :
                        '<span style="background: rgba(255,140,0,0.2); color: #FF8C00; padding: 2px 6px; border-radius: 4px; font-size: 10px; font-weight: bold;">🔴 ESEDÉKES</span>';
                    
                    let subInfo = booking.username.startsWith("telefon_") ? "📞 Telefonos időpontfoglalás" : booking.username;
                    let realName = userNames[booking.username] || booking.name || booking.username;

                    html += '<div style="display: flex; align-items: center; gap: 8px;">';
                    html += '<div style="text-align: right;"><strong style="color: #FF8C00; font-size: 13px;">' + realName + '</strong><br/><small style="color: #888; font-size: 10px;">' + subInfo + '</small></div>';
                    html += statusBadge;
                    
                    if (!isCompleted) {
                        html += '<button onclick="completeBooking(\'' + slotKey + '\')" style="background: #27AE60; color: #fff; padding: 3px 6px; font-size: 10px; border: none; border-radius: 4px; font-weight: bold;">Elvégzett</button>';
                    }
                    html += '<button onclick="deleteBooking(\'' + slotKey + '\')" style="background: #C0392B; color: #fff; padding: 3px 6px; font-size: 10px; border: none; border-radius: 4px; font-weight: bold;">Törlés</button>';
                    html += '</div>';
                } else {
                    html += '<div style="display: flex; align-items: center; gap: 8px;">';
                    html += '<span style="color: #27AE60; font-weight: bold; font-size: 12px;">Szabad</span>';
                    html += '<button onclick="adminBookSlot(\'' + slotKey + '\')" style="background: #FF8C00; color: #000; padding: 3px 8px; font-size: 11px; border: none; border-radius: 4px; font-weight: bold;">Foglalás</button>';
                    html += '</div>';
                }
                html += '</div>';
            });

            body.innerHTML = html;
        }

        function adminBookSlot(slotKey) {
            let clientName = prompt("Add meg az ügyfél nevét / telefonos rendelés adatait:", "Telefonos Ügyfél");
            if (!clientName) return;
            window.location.href = '/admin?pass=__ADMIN_SECRET__&action=admin_book&slot=' + encodeURIComponent(slotKey) + '&name=' + encodeURIComponent(clientName);
        }

        function completeBooking(slotKey) {
            if (confirm("Biztosan elvégzetté nyilvánítod ezt a foglalást (" + slotKey + ")?")) {
                window.location.href = '/admin?pass=__ADMIN_SECRET__&action=complete_booking&slot=' + encodeURIComponent(slotKey);
            }
        }

        function deleteBooking(slotKey) {
            if (confirm("Biztosan törölni/lemondani szeretnéd ezt a foglalást (" + slotKey + ")?")) {
                window.location.href = '/admin?pass=__ADMIN_SECRET__&action=delete_booking&slot=' + encodeURIComponent(slotKey);
            }
        }

        function toggleUserTitleTab(username) {
            let panel = document.getElementById('data-panel-' + username);
            if (panel) {
                panel.style.display = (panel.style.display === 'none' || panel.style.display === '') ? 'block' : 'none';
            }
        }

        function toggleUserInvoiceTab(username) {
            let panel = document.getElementById('invoice-panel-' + username);
            if (panel) {
                panel.style.display = (panel.style.display === 'none' || panel.style.display === '') ? 'block' : 'none';
            }
        }

        window.onload = function() {
            for (let u in persistentBubbles) {
                if (persistentBubbles[u]) { createOrUpdateBubble(u, false); }
            }
            checkMessages();
            renderSingleMonthCalendar();
        };

        function checkMessages() {
            fetch('/admin_api_messages?pass=__ADMIN_SECRET__')
            .then(res => res.json())
            .then(chats => {
                let userMessages = {};
                chats.forEach(c => {
                    if (c.sender !== "Lenner Műhely" && c.sender) {
                        if (!userMessages[c.sender]) userMessages[c.sender] = [];
                        userMessages[c.sender].push(c);
                    }
                });
                let shouldPlaySound = false;
                for (let u in userMessages) {
                    let count = userMessages[u].length;
                    if (!(u in userLastSeenCount) || count > userLastSeenCount[u]) {
                        createOrUpdateBubble(u, true);
                        if (isChatOpen && currentChatUser === u) {
                            userLastSeenCount[u] = count;
                        } else {
                            shouldPlaySound = true;
                        }
                    }
                }
                setStorage('userLastSeenCount', userLastSeenCount);
                if (shouldPlaySound) { playNotificationSound(); }
                if (isChatOpen && currentChatUser) {
                    renderChatMessages(chats, currentChatUser);
                    if (userMessages[currentChatUser]) {
                        userLastSeenCount[currentChatUser] = userMessages[currentChatUser].length;
                        setStorage('userLastSeenCount', userLastSeenCount);
                    }
                }
                let logSidebar = document.getElementById('log-sidebar');
                if (logSidebar.style.display === 'flex' && currentLogUser) {
                    loadLoggedChats(currentLogUser);
                }
            }).catch(e => {});

            fetch('/admin_api_status?pass=__ADMIN_SECRET__')
            .then(res => res.json())
            .then(statuses => {
                let tbody = document.getElementById('users-tbody');
                if (!tbody) return;
                
                for (let user in statuses) {
                    let dot = document.getElementById('status-dot-' + user);
                    if (dot) {
                        if (statuses[user]) {
                            dot.className = "status-dot status-online";
                            dot.title = "Online (Aktív)";
                            dot.setAttribute('data-online', '1');
                        } else {
                            dot.className = "status-dot status-offline";
                            dot.title = "Offline (Inaktív)";
                            dot.setAttribute('data-online', '0');
                        }
                    }
                }

                let tbodyElem = document.getElementById('users-tbody');
                let rows = Array.from(tbodyElem.querySelectorAll('tr[data-user-row]'));
                
                rows.sort((a, b) => {
                    let dotA = a.querySelector('.status-dot');
                    let dotB = b.querySelector('.status-dot');
                    let onA = dotA ? parseInt(dotA.getAttribute('data-online') || '0') : 0;
                    let onB = dotB ? parseInt(dotB.getAttribute('data-online') || '0') : 0;

                    if (onA !== onB) {
                        return onB - onA;
                    }
                    let nameA = a.getAttribute('data-username').toLowerCase();
                    let nameB = b.getAttribute('data-username').toLowerCase();
                    return nameA.localeCompare(nameB);
                });

                rows.forEach(r => tbodyElem.appendChild(r));

            }).catch(e => {});

            fetch('/admin_api_notifications?pass=__ADMIN_SECRET__')
            .then(res => res.json())
            .then(notifs => {
                let unread = notifs.filter(n => !n.read);
                let container = document.getElementById('booking-notifications-container');
                if (!container) {
                    let c = document.createElement('div');
                    c.id = 'booking-notifications-container';
                    c.style.cssText = 'position: fixed; bottom: 85px; right: 20px; display: flex; flex-direction: column; gap: 10px; z-index: 1002;';
                    document.body.appendChild(c);
                    container = c;
                }
                let html = '';
                unread.forEach(n => {
                    html += '<div class="user-bubble blinking" style="background: #27AE60; width: 240px; cursor: pointer;" onclick="ackNotification(\'' + n.id + '\')">🔔 ' + n.text + '</div>';
                });
                container.innerHTML = html;
                if (unread.length > 0 && (!window.lastNotifCount || unread.length > window.lastNotifCount)) {
                    playNotificationSound();
                }
                window.lastNotifCount = unread.length;
            }).catch(e => {});
        }

        function ackNotification(id) {
            fetch('/admin_api_ack_notification', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ id: id })
            }).then(() => {
                checkMessages();
            });
        }

        setInterval(checkMessages, 3000);

        function createOrUpdateBubble(username, isBlinking) {
            let container = document.getElementById('bubbles-container');
            let bubbleId = 'bubble-' + username;
            let bubble = document.getElementById(bubbleId);
            if (!bubble) {
                bubble = document.createElement('div');
                bubble.id = bubbleId;
                bubble.className = 'user-bubble';
                bubble.onclick = function() { toggleUserChat(username); };
                container.appendChild(bubble);
            }
            let displayName = userNames[username] || username;
            if (isBlinking && (!isChatOpen || currentChatUser !== username)) {
                bubble.innerText = "Új üzenet: " + displayName;
                bubble.classList.add('blinking');
            } else {
                bubble.innerText = displayName;
                bubble.classList.remove('blinking');
            }
            persistentBubbles[username] = true;
            setStorage('persistentBubbles', persistentBubbles);
        }

        function toggleUserChat(username) {
            let modal = document.getElementById('chat-modal');
            let bubble = document.getElementById('bubble-' + username);
            let displayName = userNames[username] || username;
            if (isChatOpen && currentChatUser === username) {
                modal.style.display = 'none';
                isChatOpen = false;
                if (bubble) bubble.classList.remove('blinking');
            } else {
                currentChatUser = username;
                document.getElementById('chat-title').innerText = "Chat: " + displayName;
                modal.style.display = 'flex';
                isChatOpen = true;
                if (bubble) {
                    bubble.innerText = displayName;
                    bubble.classList.remove('blinking');
                }
                fetch('/admin_api_messages?pass=__ADMIN_SECRET__')
                .then(res => res.json())
                .then(chats => {
                    let uMsgs = chats.filter(c => c.sender === username);
                    userLastSeenCount[username] = uMsgs.length;
                    setStorage('userLastSeenCount', userLastSeenCount);
                    renderChatMessages(chats, username);
                    fetch('/admin?pass=__ADMIN_SECRET__&action=ack&user=' + encodeURIComponent(username));
                });
            }
        }

        function closeChatCompletely(event) {
            event.stopPropagation();
            let modal = document.getElementById('chat-modal');
            modal.style.display = 'none';
            isChatOpen = false;
            if (currentChatUser) {
                let bubble = document.getElementById('bubble-' + currentChatUser);
                if (bubble) bubble.remove();
                delete persistentBubbles[currentChatUser];
                setStorage('persistentBubbles', persistentBubbles);
                currentChatUser = "";
            }
        }

        function toggleLoggedChats(username) {
            let sidebar = document.getElementById('log-sidebar');
            let displayName = userNames[username] || username;
            if (sidebar.style.display === 'flex' && currentLogUser === username) {
                sidebar.style.display = 'none';
                currentLogUser = "";
            } else {
                currentLogUser = username;
                document.getElementById('log-title').innerText = "Napló: " + displayName;
                sidebar.style.display = 'flex';
                loadLoggedChats(username);
            }
        }

        function loadLoggedChats(username) {
            fetch('/admin_api_logs?pass=__ADMIN_SECRET__')
            .then(res => res.json())
            .then(logs => {
                let body = document.getElementById('log-body');
                let html = '';
                let userLogs = logs.filter(msg => {
                    let s = msg.sender || "";
                    let t = msg.target || "";
                    return s === username || t === username;
                });
                if (userLogs.length === 0) {
                    html = '<div style="color: #888; text-align: center; margin-top: 20px;">Nincsenek még naplózott üzenetek ehhez a felhasználóhoz.</div>';
                } else {
                    userLogs.forEach(msg => {
                        let isMe = (msg.sender === "Lenner Műhely");
                        let bubbleClass = isMe ? "msg-admin" : "msg-user";
                        let senderLabel = isMe ? "Lenner Műhely" : (userNames[msg.sender] || msg.sender);
                        let timeStr = msg.timestamp ? ' [' + msg.timestamp + ']' : '';
                        html += '<div>' +
                            '<small style="display:block; font-size:10px; opacity:0.7;">' + senderLabel + timeStr + '</small>' +
                            '<div class="message-bubble ' + bubbleClass + '">' + msg.text + '</div>' +
                        '</div>';
                    });
                }
                body.innerHTML = html;
                body.scrollTop = body.scrollHeight;
            });
        }

        function saveLogAsDoc() {
            if (!currentLogUser) return;
            fetch('/admin_api_logs?pass=__ADMIN_SECRET__')
            .then(res => res.json())
            .then(logs => {
                let userLogs = logs.filter(msg => {
                    let s = msg.sender || "";
                    let t = msg.target || "";
                    return s === currentLogUser || t === currentLogUser;
                });
                if (userLogs.length === 0) {
                    alert("Nincs mit menteni, ehhez a felhasználóhoz nincsenek üzenetek.");
                    return;
                }
                let displayName = userNames[currentLogUser] || currentLogUser;
                let docContent = '<html xmlns:o="urn:schemas-microsoft-com:office:office" xmlns:w="urn:schemas-microsoft-com:office:word" xmlns="http://www.w3.org/1999/xhtml">' +
                '<head><meta charset="utf-8"><title>Napló - ' + displayName + '</title></head>' +
                '<body style="font-family: Arial, sans-serif; color: #000; padding: 20px;">' +
                    '<h2 style="color: #FF8C00;">Lenner Gumiszerviz - Naplózott Beszélgetés</h2>' +
                    '<p><strong>Ügyfél:</strong> ' + displayName + '</p>' +
                    '<hr style="border: 1px solid #FF8C00;"/>' +
                    '<div style="margin-top: 20px;">';

                userLogs.forEach(msg => {
                    let senderLabel = (msg.sender === "Lenner Műhely") ? "Lenner Műhely (Admin)" : (userNames[msg.sender] || msg.sender);
                    let timeStr = msg.timestamp ? ' - ' + msg.timestamp : '';
                    docContent += '<div style="margin-bottom: 12px; padding: 8px; background: #f4f4f4; border-left: 4px solid #FF8C00;">' +
                        '<small style="color: #666; font-size: 11px;"><strong>' + senderLabel + '</strong>' + timeStr + '</small><br/>' +
                        '<span style="font-size: 14px; display:inline-block; margin-top:4px;">' + msg.text + '</span>' +
                    '</div>';
                });

                docContent += '</div></body></html>';

                let blob = new Blob(['\\ufeff' + docContent], { type: 'application/msword;charset=utf-8' });
                let url = URL.createObjectURL(blob);
                let a = document.createElement('a');
                a.href = url;
                a.download = 'naplo_' + displayName + '.doc';
                document.body.appendChild(a);
                a.click();
                document.body.removeChild(a);
                URL.revokeObjectURL(url);
            });
        }

        function confirmDelete(username) {
            let displayName = userNames[username] || username;
            if (confirm("Biztosan szeretnéd törölni ezt a felhasználót (" + displayName + ") és minden üzenetét?")) {
                let pB = getStorage('persistentBubbles');
                delete pB[username];
                setStorage('persistentBubbles', pB);
                let uLS = getStorage('userLastSeenCount');
                delete uLS[username];
                setStorage('userLastSeenCount', uLS);
                window.location.href = '/admin?pass=__ADMIN_SECRET__&action=delete_user&user=' + encodeURIComponent(username);
            }
        }

        function confirmClearChat(username) {
            let displayName = userNames[username] || username;
            if (confirm("Biztosan törölni szeretnéd " + displayName + " chatelőzményét? (A naplózott előzmények megmaradnak!)")) {
                let pB = getStorage('persistentBubbles');
                delete pB[username];
                setStorage('persistentBubbles', pB);
                let uLS = getStorage('userLastSeenCount');
                delete uLS[username];
                setStorage('userLastSeenCount', uLS);
                window.location.href = '/admin?pass=__ADMIN_SECRET__&action=clear_chat&user=' + encodeURIComponent(username);
            }
        }

        function renderChatMessages(chats, username) {
            let body = document.getElementById('chat-body');
            let html = '';
            chats.forEach(msg => {
                if (msg.sender === username || (msg.sender === "Lenner Műhely" && msg.target === username)) {
                    let isMe = (msg.sender === "Lenner Műhely");
                    let bubbleClass = isMe ? "msg-admin" : "msg-user";
                    let flexAlign = isMe ? "align-items: flex-end;" : "align-items: flex-start;";
                    let senderName = isMe ? "Én (Műhely)" : (userNames[msg.sender] || msg.sender);
                    let timeStr = msg.timestamp ? ' [' + msg.timestamp + ']' : '';
                    html += '<div style="display: flex; flex-direction: column; ' + flexAlign + ' width: 100%; margin-bottom: 8px;">' +
                        '<small style="font-size: 10px; opacity: 0.7; margin-bottom: 2px;">' + senderName + timeStr + '</small>' +
                        '<div class="message-bubble ' + bubbleClass + '">' + msg.text + '</div>' +
                    '</div>';
                }
            });
            body.innerHTML = html;
            body.scrollTop = body.scrollHeight;
        }

        function sendAdminReply() {
            let input = document.getElementById('reply-text');
            let text = input.value.trim();
            if(!text || !currentChatUser) return;
            fetch('/admin?pass=__ADMIN_SECRET__&action=reply&user=' + encodeURIComponent(currentChatUser) + '&text=' + encodeURIComponent(text))
            .then(() => {
                input.value = '';
                fetch('/admin_api_messages?pass=__ADMIN_SECRET__')
                .then(res => res.json())
                .then(chats => {
                    let uMsgs = chats.filter(c => c.sender === currentChatUser);
                    userLastSeenCount[currentChatUser] = uMsgs.length;
                    setStorage('userLastSeenCount', userLastSeenCount);
                    renderSingleMonthCalendar();
                    renderChatMessages(chats, currentChatUser);
                    let logSidebar = document.getElementById('log-sidebar');
                    if (logSidebar.style.display === 'flex' && currentLogUser === currentChatUser) {
                        loadLoggedChats(currentLogUser);
                    }
                });
            });
        }
    </script>
</head>
<body>
    <div class="header-container">
        <h1>Lenner Gumiszerviz - Műhely Vezérlőpult</h1>
        <button id="sound-btn" class="sound-toggle-btn" onclick="toggleSound()">🔊 Hang: BE</button>
    </div>
    
    <!-- HÁROM FÜL ALUL/FELÜL: Ügyfél nyilvántartás, Alkatrész megrendelések, Gumiabroncs megrendelések -->
    <div style="display: flex; gap: 15px; justify-content: flex-start; align-items: center; margin-bottom: 25px; flex-wrap: wrap;">
        <button onclick="toggleClientRegistry()" style="background: #FF8C00; color: #000; font-size: 15px; padding: 10px 20px; border-radius: 6px; border: none; font-weight: bold; cursor: pointer;">
            📋 Ügyfél nyilvántartás (__USER_COUNT__)
        </button>
        <button onclick="alert('Alkatrész megrendelések panellistája megnyitva...')" style="background: #FF8C00; color: #000; font-size: 15px; padding: 10px 20px; border-radius: 6px; border: none; font-weight: bold; cursor: pointer;">
            ⚙️ Alkatrész megrendelések
        </button>
        <button onclick="alert('Gumiabroncs megrendelések panellistája megnyitva...')" style="background: #FF8C00; color: #000; font-size: 15px; padding: 10px 20px; border-radius: 6px; border: none; font-weight: bold; cursor: pointer;">
            🛞 Gumiabroncs megrendelések
        </button>
    </div>

    <div id="client-registry-card" class="card" style="display: none !important;">
        <h2>Regisztrált Felhasználók (__USER_COUNT__)</h2>
        <table>
            <thead>
                <tr><th>Névsor</th><th>Adatok kezelése</th><th>Utolsó bejelentkezés</th><th>Műveletek</th></tr>
            </thead>
            <tbody id="users-tbody">
                __USERS_TABLE_HTML__
            </tbody>
        </table>
    </div>

    <!-- EGYÜTTESEN BALRA NAPTÁR, JOBBRA NAPI MUNKAREND -->
    <div style="display: flex; gap: 25px; flex-wrap: wrap; justify-content: center; align-items: stretch; width: 100%;">
        <!-- BAL OLDAL: Hónap naptár ablak -->
        <div class="card" style="flex: 1; min-width: 380px; max-width: 550px; padding: 25px; margin: 0; display: flex; flex-direction: column; justify-content: space-between;">
            <div>
                <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 20px;">
                    <button onclick="changeMonth(-1)" style="background: #222; color: #FF8C00; border: 1px solid #FF8C00; padding: 10px 18px; font-size: 18px; border-radius: 6px; font-weight: bold; cursor: pointer;">❮ Előző</button>
                    <h2 id="admin-month-title" style="color: #FF8C00; font-size: 24px; margin: 0;">2027. Január</h2>
                    <button onclick="changeMonth(1)" style="background: #222; color: #FF8C00; border: 1px solid #FF8C00; padding: 10px 18px; font-size: 18px; border-radius: 6px; font-weight: bold; cursor: pointer;">Következő ❯</button>
                </div>
                <p style="color: #aaa; font-size: 14px; text-align: center; margin-bottom: 20px;">Kattints bármelyik hétköznapra a napi munkaórák és foglalások megtekintéséhez.</p>
            </div>
            <div id="admin-single-month-container" style="flex: 1; display: flex; flex-direction: column; justify-content: center;">
                <!-- Hónap nagy naptára -->
            </div>
        </div>

        <!-- JOBB OLDAL: Napi munkarend és foglalások ablak -->
        <div class="card" id="side-schedule-card" style="flex: 1; min-width: 380px; max-width: 550px; padding: 25px; margin: 0; display: flex; flex-direction: column;">
            <h3 id="side-schedule-title" style="color: #FF8C00; font-size: 20px; margin-top: 0; margin-bottom: 15px;">Napi Munkarend & Foglalások</h3>
            <div id="side-schedule-body" style="display: flex; flex-direction: column; gap: 8px;">
                <p style="color: #888; text-align: center; margin-top: 150px;">Kattints a naptárban egy napra a részletes munkaórák megtekintéséhez.</p>
            </div>
        </div>
    </div>

    <!-- JOBB OLDALI NAPLÓZOTT BESZÉLGETÉS SÁV -->
    <div id="log-sidebar">
        <div id="log-header">
            <span id="log-title">Naplózott beszélgetés</span>
            <div class="log-header-buttons">
                <button onclick="saveLogAsDoc()" style="background: #FF8C00; color: #000; padding: 2px 10px; margin:0; font-weight:bold;">Mentés</button>
                <button onclick="let sb=document.getElementById('log-sidebar'); sb.style.display='none'; currentLogUser='';" style="background: #444; color: #fff; padding: 2px 8px; margin:0;">X</button>
            </div>
        </div>
        <div id="log-body"></div>
    </div>

    <div id="bubbles-container"></div>

    <div id="chat-modal">
        <div id="chat-header">
            <span id="chat-title">Chat</span>
            <button onclick="closeChatCompletely(event)" style="background: #444; color: #fff; padding: 2px 8px; margin:0;">X</button>
        </div>
        <div id="chat-body"></div>
        <div id="chat-footer">
            <input type="text" id="reply-text" placeholder="Írd be a választ..." onkeydown="if(event.key==='Enter') sendAdminReply();">
            <button onclick="sendAdminReply()">Küldés</button>
        </div>
    </div>

</body>
</html>
"""

    return template.replace("__BOOKINGS_JSON__", bookings_json) \
                  .replace("__USER_NAMES_JSON__", user_names_json) \
                  .replace("__ADMIN_SECRET__", admin_secret) \
                  .replace("__USER_COUNT__", str(user_count)) \
                  .replace("__USERS_TABLE_HTML__", users_table_html)
