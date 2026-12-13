/* Fills the text pages from data/pages/*.json, the files edited in the CMS.
   The markup and the styles stay in the HTML; only the words and the lists
   come from the JSON. */
(function pageContent() {
    const name = document.body.dataset.contentPage;
    if (!name) return;

    const PLAY_ICON = '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M8 5v14l11-7z"/></svg>';
    const YOUTUBE_ICON = '<svg xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24" stroke="currentColor"><path stroke-linecap="butt" stroke-linejoin="miter" stroke-width="2" d="M10 6H6a2 2 0 00-2 2v10a2 2 0 002 2h10a2 2 0 002-2v-4M14 4h6m0 0v6m0-6L10 14"/></svg>';

    const byId = (id) => document.getElementById(id);

    function setText(id, value) {
        const element = byId(id);
        if (element && typeof value === 'string') element.textContent = value;
    }

    function node(tag, className) {
        const element = document.createElement(tag);
        if (className) element.className = className;
        return element;
    }

    function plural(count, one, many) {
        return count + ' ' + (count === 1 ? one : many);
    }

    function videoSection(section) {
        const wrapper = node('section');
        const heading = node('h2');
        heading.textContent = section.title || '';
        if (section.period) {
            const period = node('span');
            period.textContent = '(' + section.period + ')';
            heading.append(' ', period);
        }

        const grid = node('div', 'card-grid');
        grid.replaceChildren(...(Array.isArray(section.videos) ? section.videos : []).map(videoCard));
        wrapper.append(heading, grid);
        return wrapper;
    }

    function videoCard(video) {
        const title = video.title || '';
        const playerTitle = video.video_title || title;

        const card = node('article', 'card');

        const button = node('button', 'frame');
        button.type = 'button';
        button.dataset.video = video.id;
        button.dataset.title = playerTitle;
        button.setAttribute('aria-label', 'Riproduci: ' + playerTitle);

        const image = document.createElement('img');
        image.src = 'https://i.ytimg.com/vi/' + encodeURIComponent(video.id) + '/' +
            (video.thumbnail || 'hqdefault') + '.jpg';
        image.alt = '';
        image.loading = 'lazy';

        const veil = node('span', 'veil');
        const play = node('span', 'play');
        play.setAttribute('aria-hidden', 'true');
        play.innerHTML = PLAY_ICON;
        button.append(image, veil, play);

        const body = node('div', 'card__body');
        const text = node('div');
        const heading = node('h3');
        heading.textContent = title;
        const meta = node('p', 'card__meta');
        meta.textContent = video.meta || '';
        text.append(heading, meta);

        const link = node('a', 'card__link');
        link.href = 'https://www.youtube.com/watch?v=' + encodeURIComponent(video.id);
        link.target = '_blank';
        link.rel = 'noopener noreferrer';
        link.title = 'Apri su YouTube';
        link.setAttribute('aria-label', 'Apri «' + playerTitle + '» su YouTube');
        link.innerHTML = YOUTUBE_ICON;

        body.append(text, link);
        card.append(button, body);
        return card;
    }

    function trackItem(track, index) {
        const item = node('li');
        const button = node('button', 'playlist__item');
        button.type = 'button';
        button.dataset.track = track.track;
        button.dataset.title = track.title;
        button.dataset.artist = track.artist;
        button.setAttribute('aria-current', index === 0 ? 'true' : 'false');

        const number = node('span', 'playlist__index');
        number.textContent = String(index + 1).padStart(2, '0');

        const song = node('span', 'playlist__song');
        const title = node('span', 'playlist__title');
        title.textContent = track.title;
        const artist = node('span', 'playlist__artist');
        artist.textContent = track.artist;
        song.append(title, artist);

        const time = node('span', 'playlist__time');
        time.textContent = track.duration || '';

        button.append(number, song, time);
        item.append(button);
        return item;
    }

    function playerFrame(track) {
        const iframe = document.createElement('iframe');
        iframe.src = 'https://open.spotify.com/embed/track/' + encodeURIComponent(track.track) +
            '?utm_source=generator&theme=0';
        iframe.title = track.title + ' · ' + track.artist;
        iframe.loading = 'lazy';
        iframe.allow = 'autoplay; clipboard-write; encrypted-media; fullscreen; picture-in-picture';
        return iframe;
    }

    const renderers = {
        frontespizio(data) {
            setText('frontispiece-kicker', data.kicker);
            setText('frontispiece-enter-label', data.cta_label);

            const title = byId('frontispiece-title');
            if (title && data.title_first && data.title_second) {
                const first = node('span');
                first.textContent = data.title_first;
                const second = node('span');
                second.textContent = data.title_second;
                title.replaceChildren(first, second);
            }

            const quote = byId('frontispiece-quote');
            if (quote && typeof data.quote === 'string') quote.innerHTML = data.quote;

            const image = byId('frontispiece-photo');
            if (image) {
                if (data.photo) image.src = data.photo;
                if (data.photo_alt) image.alt = data.photo_alt;
            }
            const source = byId('frontispiece-photo-webp');
            if (source && data.photo_webp) source.srcset = data.photo_webp;
        },

        credits(data) {
            setText('credits-heading', data.heading);
            setText('credits-intro', data.intro);
        },

        video(data) {
            setText('video-heading', data.heading);
            setText('video-intro', data.intro);

            const sections = Array.isArray(data.sections) ? data.sections : [];
            const total = sections.reduce((sum, section) =>
                sum + (Array.isArray(section.videos) ? section.videos.length : 0), 0);
            setText('counter', plural(total, 'video', 'video'));

            const container = byId('video-sections');
            if (container) container.replaceChildren(...sections.map(videoSection));
        },

        playlist(data) {
            setText('playlist-heading', data.heading);
            setText('playlist-intro', data.intro);

            const tracks = Array.isArray(data.tracks) ? data.tracks : [];
            setText('counter', plural(tracks.length, 'brano', 'brani'));

            const link = byId('playlist-spotify-link');
            if (link && data.spotify_playlist_url) link.href = data.spotify_playlist_url;

            const list = byId('list');
            if (list) list.replaceChildren(...tracks.map(trackItem));

            const player = byId('player');
            if (player && tracks[0]) player.replaceChildren(playerFrame(tracks[0]));
        },
    };

    fetch('data/pages/' + name + '.json', { cache: 'no-cache' })
        .then((response) => {
            if (!response.ok) throw new Error('HTTP ' + response.status);
            return response.json();
        })
        .then((data) => {
            const render = renderers[name];
            if (render) render(data);
        })
        .catch((error) => {
            console.error('Impossibile caricare i contenuti di questa pagina.', error);
            const message = byId('content-error');
            if (message) message.classList.remove('hidden');
        });
})();
