import {Composition} from 'remotion';
import {checkNames, NAMES} from './names';
import type {Plan} from './plan';
import {Short} from './Short';

const EMPTY: Plan = {name: 'empty', fps: 60, width: 1080, height: 1920, frames: 1, fine: false, preview: '', cast: {}, builds: {}, faces: {}, captions: [], shots: [], sheet: null, measure: false, every_picture: false};

export const Root: React.FC = () => (
	<Composition
		id="Short"
		component={Short}
		defaultProps={EMPTY}
		durationInFrames={1}
		fps={60}
		width={1080}
		height={1920}
		calculateMetadata={({props}) => {
			if (props.sheet?.kind === 'names') console.debug(`KIT|${JSON.stringify({names: NAMES})}`);
			checkNames(props);
			return {durationInFrames: props.frames, fps: props.fps, width: props.width, height: props.height};
		}}
	/>
);
