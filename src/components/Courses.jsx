import { COURSES, PHONE } from '../data.js';
import Reveal from './Reveal.jsx';

export default function Courses() {
  return (
    <section className="section" id="corsi" aria-labelledby="corsi-titolo">
      <div className="container">
        <header className="section-head split-head">
          <Reveal>
            <p className="eyebrow">Corsi</p>
            <h2 id="corsi-titolo">Strumento, voce e produzione</h2>
          </Reveal>
          <Reveal as="p" className="lead" delay={120}>
            Lezioni individuali e di gruppo per principianti ed esperti. La prima lezione di prova è gratuita e senza
            impegno.
          </Reveal>
        </header>

        <ul className="course-list">
          {COURSES.map((course, i) => (
            <Reveal as="li" key={course} delay={i * 60}>
              <span className="num" aria-hidden="true">
                {String(i + 1).padStart(2, '0')}
              </span>
              <span className="course-name">{course}</span>
            </Reveal>
          ))}
        </ul>

        <Reveal delay={200}>
          <a className="btn btn-outline" href={PHONE.href}>
            Prenota la lezione di prova
          </a>
        </Reveal>
      </div>
    </section>
  );
}
