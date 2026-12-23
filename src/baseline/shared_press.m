% The shared press. Run this script in MATLAB. No extra toolboxes needed.
% Each pair makes one product. Workers A and B have different press times.
% They have to finish both parts before they can start their next product.
clear
rng(528600)
teams = 6;
period = 12;               % duration of each part if no one has to wait
gaps = [5 7];              % B first requests the press this many ticks after A
horizon = 2400;
trials = 12;               % set to 512 for a comparison at the report scale
exceptions = [0 0.10 1];   % probability a lottery replaces oldest-first service
joined = true;             % false lets each worker restart independently
startMode = 0;             % 0 random, 1 inherited, 2 inherited + one delay
assert(teams>=1 && teams<=period/2 && all(gaps>0 & gaps<period))
first = nan(trials,numel(gaps),numel(exceptions));
for r = 1:trials
    % Matched inputs. Every combination sees the same starting times and draws.
    launch = randi(period,1,teams)-1;
    if startMode > 0
        assert(period==12 && teams==6 && all(ismember(gaps,[5 7])))
        launch = 0:2:10;
        launch = launch + randi(2)-1;
        if startMode==2
            i = randi(teams);
            launch(i) = launch(i)+1;
        end
    end
    draw = rand(1,horizon);
    flip = rand(1,horizon);
    for g = 1:numel(gaps)
        for h = 1:numel(exceptions)
            [first(r,g,h),waiting] = workshop(launch,period,gaps(g),joined,exceptions(h),draw,flip);
            if r==1 && h==1
                example(g,:) = waiting; %#ok<SAGROW>
            end
        end
    end
end
disp('Fraction with two full cycles free of press delays by the end')
disp('Rows follow gaps. Columns follow exception probabilities.')
disp(reshape(mean(~isnan(first),1),numel(gaps),numel(exceptions)))
figure('Color','w')
subplot(2,1,1)
plot(movmean(example',period))
ylabel('Workers waiting'); xlabel('Tick')
title('One matched trial under oldest-first service')
legend(compose('Gap %d',gaps),'Location','best')
subplot(2,1,2)
bar(100*reshape(mean(~isnan(first),1),numel(gaps),numel(exceptions)))
set(gca,'XTick',1:numel(gaps),'XTickLabel',string(gaps))
xlabel('Gap between requests'); ylabel('Settled workshops (%)')
legend(compose('Lottery %.0f%%',100*exceptions),'Location','bestoutside')
ylim([0 100]); grid on

function [first,waiting] = workshop(launch,P,d,joined,prob,draw,flip)
% Column i is a team. Row 1 is A and row 2 is B.
due = [launch; launch+d];
finish = zeros(size(due));
waiting = zeros(size(draw));
first = NaN;
quiet = 0;
for t = 0:numel(draw)-1
    ready = find(due<=t);
    waiting(t+1) = max(0,numel(ready)-1);
    if ~isempty(ready)
        if flip(t+1)>=prob
            ready = ready(due(ready)==min(due(ready)));
        end
        % Every remaining worker has the same chance of being served.
        w = ready(1+floor(draw(t+1)*numel(ready)));
        [part,i] = ind2sub(size(due),w);
        if joined
            due(w) = Inf;     % this part has used the press
            finish(w) = t+P-(part-1)*d;
            if all(isinf(due(:,i)))
                next = max(finish(:,i));
                due(:,i) = [next; next+d];
            end
        else
            due(w) = t+P;
        end
    end
    % Observer only. Neither worker sees this measurement.
    if waiting(t+1)==0
        quiet = quiet+1;
    else
        quiet = 0;
    end
    if quiet==2*P && isnan(first)
        first = t+1;
    end
    if ~isnan(first)
        assert(waiting(t+1)==0)
    end
end
end
