import { useInView } from '../motion.js';

/** Dissolvenza + salita quando l'elemento entra nel viewport. */
export default function Reveal({ as: Tag = 'div', delay = 0, className = '', style, children, ...rest }) {
  const [ref, inView] = useInView();
  const classes = ['reveal', inView ? 'is-in' : '', className].filter(Boolean).join(' ');
  return (
    <Tag ref={ref} className={classes} style={{ '--d': `${delay}ms`, ...style }} {...rest}>
      {children}
    </Tag>
  );
}
